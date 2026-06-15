from datetime import datetime

from Session_23.BTVN.BTVN01.utils.file_helper import create_log_dir
from Session_23.BTVN.BTVN01.core.geo_calculator import calculate_distance
from Session_23.BTVN.BTVN01.core.time_estimator import predict_eta


def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... ", end="")

    log_dir = "logs"
    create_log_dir(log_dir)
    print("Thành công.")
    print("---------------------------------------------------------------------------")

    trips = [
        {
            "code": "TRK-001",
            "origin": (21.0278, 105.8342),
            "destination": (10.8231, 106.6297),
            "departure": "2026-06-10T08:00:00",
            "deadline": "2026-06-11T23:59:59",
            "speed": 60,
        },
        {
            "code": "TRK-002",
            "origin": (20.9591, 105.8117),
            "destination": (16.0471, 108.2068),
            "departure": "2026-06-10T09:30:00",
            "deadline": "2026-06-10T15:00:00",
            "speed": 60,
        },
    ]

    for trip in trips:
        distance_km = calculate_distance(*trip["origin"], *trip["destination"])
        eta = predict_eta(trip["departure"], distance_km, trip["speed"])
        departure_dt = datetime.fromisoformat(trip["departure"])
        deadline_dt = datetime.fromisoformat(trip["deadline"])

        if eta <= deadline_dt:
            status = "AN TOÀN (Kịp tiến độ trước deadline)"
            deadline_text = ""
        else:
            status = f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_dt.time()})"
            deadline_text = ""

        print(f"[CHUYẾN XE {trip['code']}]")
        print(f" + Khoảng cách vận chuyển: {distance_km:,.2f} km")
        print(f" + Thời gian khởi hành: {departure_dt}")
        print(f" + Dự kiến cập bến (ETA): {eta}")
        print(f" + Trạng thái: {status}\n")

    print("========================================================")


if __name__ == "__main__":
    main()
