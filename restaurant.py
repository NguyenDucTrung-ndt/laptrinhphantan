"""Mô phỏng bếp Thủy Tạ bằng thư viện chuẩn Python."""
import argparse
from dataclasses import dataclass
from datetime import datetime
import queue
import random
import threading
import time


MENU = (
    "Phở bò", "Bún chả", "Chả cá", "Bánh cuốn", "Nem rán",
    "Bún thang", "Xôi xéo", "Cơm rang", "Gà hấp lá chanh", "Canh cua",
    "Cá kho riềng", "Tôm rang", "Bò xào rau cải", "Miến gà", "Bún ốc",
    "Sườn xào chua ngọt", "Đậu sốt cà chua", "Nộm hoa chuối", "Vịt om sấu", "Chè sen",
)


@dataclass(frozen=True)
class Dish:
    code: str
    name: str
    seconds: int


@dataclass(frozen=True)
class Entry:
    dish: Dish
    started: datetime
    finished: datetime
    elapsed: float


def simulate(chefs, dishes):
    jobs = queue.Queue()
    print("\nTHỰC ĐƠN THEO THỨ TỰ NHẬN")
    for dish in dishes:
        jobs.put(dish)
        print(f"{dish.code}  {dish.name:<22} {dish.seconds} giây")

    records = [[] for _ in range(chefs)]
    lock = threading.Lock()

    def cook(index):
        name = f"Đầu bếp {index + 1}"
        while True:
            try:
                dish = jobs.get_nowait()
            except queue.Empty:
                return  # Toàn bộ món đã được đưa vào hàng đợi trước khi mở bếp.
            with lock:
                print(f"{name} đang nấu món {dish.name} trong {dish.seconds} giây...", flush=True)
            started = datetime.now()
            tick = time.perf_counter()
            time.sleep(dish.seconds)
            elapsed = time.perf_counter() - tick
            entry = Entry(dish, started, datetime.now(), elapsed)
            with lock:
                records[index].append(entry)
                print(f"{name} đã hoàn thành món {dish.name}!", flush=True)
            jobs.task_done()

    workers = [threading.Thread(target=cook, args=(i,), name=f"Bếp {i+1}")
               for i in range(chefs)]
    opened = time.perf_counter()
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    duration = time.perf_counter() - opened

    print("\nNHẬT KÝ CHẾ BIẾN")
    for index, entries in enumerate(records, 1):
        for e in entries:
            print(f"{e.dish.code} | {e.dish.name} | Đầu bếp {index} | "
                  f"{e.started.isoformat(' ', timespec='milliseconds')} → "
                  f"{e.finished.isoformat(' ', timespec='milliseconds')} | {e.elapsed:.3f} s")
    print("\nĐầu bếp     Số món   Tổng giây   Các món hoàn thành")
    for index, entries in enumerate(records, 1):
        names = ", ".join(f"{e.dish.code} {e.dish.name}" for e in entries)
        print(f"{index:>7} {len(entries):>10} {sum(e.elapsed for e in entries):>11.3f}   {names or '—'}")
    print(f"Thời gian cả ca: {duration:.3f} s")
    print("Tất cả các món ăn đã được chế biến xong!")


def read_count(label, default, minimum, maximum):
    while True:
        raw = input(f"{label} [{default}]: ").strip()
        try:
            value = int(raw) if raw else default
            if minimum <= value <= maximum:
                return value
        except ValueError:
            pass
        print(f"Vui lòng nhập số nguyên từ {minimum} đến {maximum}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="Lặp lại thời gian dự kiến của thực đơn")
    args = parser.parse_args()
    chefs = read_count("Số đầu bếp (1–100)", 3, 1, 100)
    count = read_count("Số món (10–20)", 10, 10, 20)
    rng = random.Random(args.seed)
    dishes = [Dish(f"M{i:02}", name, rng.randint(1, 5))
              for i, name in enumerate(MENU[:count], 1)]
    simulate(chefs, dishes)


if __name__ == "__main__":
    main()
