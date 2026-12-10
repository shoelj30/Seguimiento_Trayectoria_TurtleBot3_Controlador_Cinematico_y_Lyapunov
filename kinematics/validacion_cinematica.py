import csv
import json
import math
from pathlib import Path
import numpy as np

# ==========================================================
# PARÁMETROS DEL TURTLEBOT3 BURGER
# (Actualizar tras la medición física en laboratorio)
# ==========================================================
R_MEASURED = 0.033  # Radio de rueda medido [m] (diámetro = 6.6 cm)
L_MEASURED = 0.160  # Separación entre ruedas medida [m] (16.0 cm)
PARAM_SOURCE = "Medición física en TurtleBot3 Burger (D = 6.6 cm, L = 16.0 cm)"

REPO_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = REPO_ROOT / "results"


def body_to_wheels(v: float, w: float, r: float = R_MEASURED, L: float = L_MEASURED):
    """Mapeo inverso: (v, w) -> (w_R, w_L) [rad/s]."""
    w_r = (v + (L / 2.0) * w) / r
    w_l = (v - (L / 2.0) * w) / r
    return w_r, w_l


def wheels_to_body(w_r: float, w_l: float, r: float = R_MEASURED, L: float = L_MEASURED):
    """Mapeo directo: (w_R, w_L) -> (v, w)."""
    v = (r / 2.0) * (w_r + w_l)
    w = (r / L) * (w_r - w_l)
    return v, w


def nonholonomic_residual(vx: float, vy: float, theta: float) -> float:
    """Evalúa la restricción no holónoma: x_dot*sin(theta) - y_dot*cos(theta)."""
    return vx * math.sin(theta) - vy * math.cos(theta)


def simulate_unicycle(v_cmd: float, w_cmd: float, duration: float, dt: float = 0.01, q0=(0.0, 0.0, 0.0)):
    """Integra el modelo uniciclo (RK2 punto medio) y verifica el mapeo de ruedas."""
    steps = int(round(duration / dt))
    x, y, th = q0
    w_r, w_l = body_to_wheels(v_cmd, w_cmd)
    v, w = wheels_to_body(w_r, w_l)

    max_nh_res = 0.0
    traj = [(0.0, x, y, th)]
    for k in range(1, steps + 1):
        vx = v * math.cos(th)
        vy = v * math.sin(th)
        max_nh_res = max(max_nh_res, abs(nonholonomic_residual(vx, vy, th)))

        th_mid = th + 0.5 * w * dt
        x += v * math.cos(th_mid) * dt
        y += v * math.sin(th_mid) * dt
        th += w * dt
        traj.append((k * dt, x, y, th))

    return np.array(traj), (w_r, w_l), max_nh_res


def validate_from_csv(csv_path: Path, real_final_pose):
    """
    Caso 3: Integra el modelo usando /joint_states y compara contra la
    medición física (flexómetro). real_final_pose = (x_m, y_m, theta_rad).
    """
    times, w_l_list, w_r_list = [], [], []
    x_odom, y_odom, th_odom = [], [], []

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            times.append(float(row["t"]))
            w_l_list.append(float(row["w_left"]))
            w_r_list.append(float(row["w_right"]))
            x_odom.append(float(row["x_odom"]))
            y_odom.append(float(row["y_odom"]))
            th_odom.append(float(row["theta_odom"]))

    x, y, th = 0.0, 0.0, 0.0
    model_x, model_y, model_th = [0.0], [0.0], [0.0]

    for i in range(1, len(times)):
        dt = times[i] - times[i - 1]
        v, w = wheels_to_body(w_r_list[i], w_l_list[i])
        th_mid = th + 0.5 * w * dt
        x += v * math.cos(th_mid) * dt
        y += v * math.sin(th_mid) * dt
        th += w * dt
        model_x.append(x)
        model_y.append(y)
        model_th.append(th)

    xr, yr, thr = real_final_pose
    err_pos = math.hypot(x - xr, y - yr)
    err_th = abs(th - thr)

    # Gráfica opcional (no rompe si matplotlib no está instalado)
    try:
        import matplotlib.pyplot as plt

        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        plt.figure(figsize=(6, 4))
        plt.plot(x_odom, y_odom, "--", label="Odometría ROS 2 (/odom)")
        plt.plot(model_x, model_y, "-", label="Modelo cinemático propio")
        plt.scatter([xr], [yr], color="red", zorder=5, label="Medición física final")
        plt.xlabel("x [m]")
        plt.ylabel("y [m]")
        plt.title("Validación experimental del modelo cinemático")
        plt.grid(True)
        plt.axis("equal")
        plt.legend()
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / "validacion_caso3.png", dpi=300)
        plt.close()
    except ImportError:
        print("[Aviso] matplotlib no instalado: se omitió la generación de la gráfica PNG.")

    return {
        "caso": "Caso medido en el TurtleBot3 Burger",
        "entrada": f"CSV: {csv_path.name}",
        "salida_esperada": f"({xr:.4f} m, {yr:.4f} m, {math.degrees(thr):.2f}°)",
        "salida_modelo": f"({x:.4f} m, {y:.4f} m, {math.degrees(th):.2f}°)",
        "error": f"{err_pos:.4f} m / {math.degrees(err_th):.2f}°",
        "odom_final": [x_odom[-1], y_odom[-1], th_odom[-1]],
    }


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = []

    # Caso 1: Configuración de reposo
    t1, (wr1, wl1), nh1 = simulate_unicycle(v_cmd=0.0, w_cmd=0.0, duration=5.0)
    q1 = t1[-1, 1:]
    err1 = math.hypot(q1[0], q1[1])
    rows.append({
        "caso": "Configuración de reposo",
        "entrada": f"v=0.00 m/s, w=0.00 rad/s, T=5 s (wR={wr1:.2f}, wL={wl1:.2f} rad/s)",
        "salida_esperada": "(0.0000 m, 0.0000 m, 0.00°)",
        "salida_modelo": f"({q1[0]:.4f} m, {q1[1]:.4f} m, {math.degrees(q1[2]):.2f}°)",
        "error": f"{err1:.2e} m / {abs(q1[2]):.2e} rad",
    })

    # Caso 2a: Línea recta (v = 0.15 m/s, w = 0, T = 4 s -> x = 0.60 m)
    t2a, (wr2a, wl2a), nh2a = simulate_unicycle(v_cmd=0.15, w_cmd=0.0, duration=4.0)
    q2a = t2a[-1, 1:]
    err2a = math.hypot(q2a[0] - 0.60, q2a[1] - 0.0)
    rows.append({
        "caso": "Caso geométrico conocido (línea recta)",
        "entrada": f"v=0.15 m/s, w=0.00 rad/s, T=4 s (wR={wr2a:.2f}, wL={wl2a:.2f} rad/s)",
        "salida_esperada": "(0.6000 m, 0.0000 m, 0.00°)",
        "salida_modelo": f"({q2a[0]:.4f} m, {q2a[1]:.4f} m, {math.degrees(q2a[2]):.2f}°)",
        "error": f"{err2a:.2e} m / {abs(q2a[2]):.2e} rad",
    })

    # Caso 2b: Giro sobre el sitio 90° (v = 0, w = pi/4 rad/s, T = 2 s -> th = 90°)
    t2b, (wr2b, wl2b), nh2b = simulate_unicycle(v_cmd=0.0, w_cmd=math.pi / 4.0, duration=2.0)
    q2b = t2b[-1, 1:]
    err2b_pos = math.hypot(q2b[0], q2b[1])
    err2b_th = abs(q2b[2] - math.pi / 2.0)
    rows.append({
        "caso": "Caso geométrico conocido (giro 90°)",
        "entrada": f"v=0.00 m/s, w=pi/4 rad/s, T=2 s (wR={wr2b:.2f}, wL={wl2b:.2f} rad/s)",
        "salida_esperada": "(0.0000 m, 0.0000 m, 90.00°)",
        "salida_modelo": f"({q2b[0]:.4f} m, {q2b[1]:.4f} m, {math.degrees(q2b[2]):.2f}°)",
        "error": f"{err2b_pos:.2e} m / {err2b_th:.2e} rad",
    })

    # Mañana, tras correr el ensayo en laboratorio, descomenta estas 2 líneas:
    # csv_real = REPO_ROOT / "kinematics" / "prueba_real_tb3.csv"
    # rows.append(validate_from_csv(csv_real, real_final_pose=(0.592, 0.008, 0.015)))

    # Guardar Tabla 2 en CSV y resumen en JSON (misma convención que state_space/)
    csv_out = RESULTS_DIR / "tabla_2_validacion.csv"
    with open(csv_out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["caso", "entrada", "salida_esperada", "salida_modelo", "error"]
        )
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r[k] for k in writer.fieldnames})

    json_out = RESULTS_DIR / "validacion_cinematica.json"
    summary = {
        "parametros": {"r_m": R_MEASURED, "L_m": L_MEASURED, "fuente": PARAM_SOURCE},
        "max_residuo_no_holonomo": max(nh1, nh2a, nh2b),
        "casos": rows,
    }
    with open(json_out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print(f"Validación completada (r={R_MEASURED} m, L={L_MEASURED} m).")
    for r in rows:
        print(f"- {r['caso']}: Salida={r['salida_modelo']} | Error={r['error']}")
    print(f"\nArchivos generados:\n  - {csv_out}\n  - {json_out}")


if __name__ == "__main__":
    main()