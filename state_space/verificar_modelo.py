"""Deduce los jacobianos y verifica el linealizado del uniciclo.

Ejecutar desde la raíz: python -m state_space.verificar_modelo
Los casos numéricos son matemáticos; no representan mediciones del TurtleBot3.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
import sympy as sp


def modelo(q: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Pose q=(x [m], y [m], theta [rad]); entrada u=(v [m/s], omega [rad/s])."""
    theta = q[2]
    v, omega = u
    return np.array([v * np.cos(theta), v * np.sin(theta), omega], dtype=float)


def diferencias_centrales(fun, punto: np.ndarray, paso: float = 1e-6) -> np.ndarray:
    columnas = []
    for i in range(len(punto)):
        delta = np.zeros_like(punto, dtype=float)
        delta[i] = paso
        columnas.append((fun(punto + delta) - fun(punto - delta)) / (2 * paso))
    return np.column_stack(columnas)


def verificar(output_dir: Path) -> dict:
    x, y, theta, v, omega = sp.symbols("x y theta v omega", real=True)
    q = sp.Matrix([x, y, theta])
    u = sp.Matrix([v, omega])
    f = sp.Matrix([v * sp.cos(theta), v * sp.sin(theta), omega])
    A = f.jacobian(q)
    B = f.jacobian(u)
    A_esperada = sp.Matrix([[0, 0, -v * sp.sin(theta)], [0, 0, v * sp.cos(theta)], [0, 0, 0]])
    B_esperada = sp.Matrix([[sp.cos(theta), 0], [sp.sin(theta), 0], [0, 1]])
    assert sp.simplify(A - A_esperada) == sp.zeros(3)
    assert sp.simplify(B - B_esperada) == sp.zeros(3, 2)

    # La suma de cuadrados descarta equilibrios con v distinto de cero.
    norma_translacion = sp.trigsimp(f[0] ** 2 + f[1] ** 2)
    assert norma_translacion == v**2
    soluciones = sp.solve([norma_translacion, f[2]], (v, omega), dict=True)
    assert soluciones == [{v: 0, omega: 0}]
    A0 = A.subs({v: 0, omega: 0})
    C0 = B.row_join(A0 * B).row_join(A0**2 * B)
    assert A0 == sp.zeros(3)
    assert C0.rank() == 2

    # Complemento: el corchete muestra la dirección que pierde el linealizado.
    # Convención [g1,g2] = Dg2*g1 - Dg1*g2.
    g1, g2 = B[:, 0], B[:, 1]
    corchete = g2.jacobian(q) * g1 - g1.jacobian(q) * g2
    determinante = sp.trigsimp(g1.row_join(g2).row_join(corchete).det())
    assert determinante == 1

    casos = []
    for etiqueta, angulo in (("E0", 0.0), ("E90", np.pi / 2), ("E180", np.pi)):
        pose = np.array([0.0, 0.0, angulo])
        entrada = np.zeros(2)
        valores = {x: 0, y: 0, theta: angulo, v: 0, omega: 0}
        An = np.array(A.subs(valores), dtype=float)
        Bn = np.array(B.subs(valores), dtype=float)
        Cn = np.column_stack((Bn, An @ Bn, An @ An @ Bn))
        rango = int(np.linalg.matrix_rank(Cn))
        residuo = float(np.linalg.norm(modelo(pose, entrada)))
        assert rango == 2 and residuo == 0
        casos.append({"caso": etiqueta, "theta_rad": float(angulo), "v_m_s": 0.0,
                      "omega_rad_s": 0.0, "norma_f": residuo, "rango_C": rango,
                      "A": An.tolist(), "B": Bn.tolist()})

    errores = []
    for angulo in (0.0, np.pi / 4, np.pi / 2, -np.pi / 3):
        pose = np.array([0.3, -0.2, angulo])
        entrada = np.array([0.12, -0.07])
        valores = {x: pose[0], y: pose[1], theta: angulo, v: entrada[0], omega: entrada[1]}
        An = np.array(A.subs(valores), dtype=float)
        Bn = np.array(B.subs(valores), dtype=float)
        A_fd = diferencias_centrales(lambda estado: modelo(estado, entrada), pose)
        B_fd = diferencias_centrales(lambda control: modelo(pose, control), entrada)
        error_A = float(np.max(np.abs(An - A_fd)))
        error_B = float(np.max(np.abs(Bn - B_fd)))
        assert error_A < 1e-8 and error_B < 1e-8
        errores.append({"theta_rad": float(angulo), "error_max_A": error_A, "error_max_B": error_B})

    resultados = {
        "alcance": "Verificación matemática del modelo cinemático. Sin datos experimentales.",
        "estado": ["x [m]", "y [m]", "theta [rad]"],
        "entrada": ["v [m/s]", "omega [rad/s]"],
        "f_simbolica": str(f), "A_simbolica": str(A), "B_simbolica": str(B),
        "equilibrios": "Toda pose (x*,y*,theta*) con v*=0 y omega*=0.",
        "rango_simbolico_C_reposo": 2,
        "corchete_g1_g2": str(corchete), "det_campos_y_corchete": str(determinante),
        "condicion_controlabilidad_no_lineal": "Modelo ideal, entradas con ambos signos y sin obstáculos locales.",
        "casos_equilibrio": casos, "comprobacion_jacobianos_por_diferencias": errores,
        "versiones": {"numpy": np.__version__, "sympy": sp.__version__},
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "verificacion_modelo.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False) + "\n")
    with (output_dir / "tabla_3_equilibrios.csv").open("w", newline="", encoding="utf-8") as archivo:
        campos = ["caso", "theta_rad", "v_m_s", "omega_rad_s", "norma_f", "rango_C"]
        escritor = csv.DictWriter(archivo, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(casos)
    return resultados


def main() -> None:
    destino = Path(__file__).resolve().parent.parent / "results"
    r = verificar(destino)
    print("Verificación simbólica y numérica: correcta")
    print("Equilibrios: toda pose con v*=0 y omega*=0")
    print("Rango de [B, AB, A²B] en reposo: 2 de 3")
    print("Determinante de [g1, g2, [g1,g2]]: 1")
    print("Error máximo de A frente a diferencias centrales:", max(e["error_max_A"] for e in r["comprobacion_jacobianos_por_diferencias"]))
    print("Error máximo de B frente a diferencias centrales:", max(e["error_max_B"] for e in r["comprobacion_jacobianos_por_diferencias"]))
    print("Resultados:", destino)


if __name__ == "__main__":
    main()
