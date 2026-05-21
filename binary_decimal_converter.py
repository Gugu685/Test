"""二进制与十进制相互转换工具。"""


def decimal_to_binary(n: int) -> str:
    """将非负十进制整数转为二进制字符串（不含 0b 前缀）。"""
    if n < 0:
        raise ValueError("仅支持非负整数")
    if n == 0:
        return "0"
    bits = []
    while n:
        bits.append(str(n & 1))
        n >>= 1
    return "".join(reversed(bits))


def binary_to_decimal(s: str) -> int:
    """将二进制字符串转为十进制整数。允许含空格或下划线分隔。"""
    s = s.strip().replace(" ", "").replace("_", "")
    if s.startswith(("0b", "0B")):
        s = s[2:]
    if not s:
        raise ValueError("二进制字符串不能为空")
    if any(c not in "01" for c in s):
        raise ValueError(f"非法二进制字符: {s!r}")
    return int(s, 2)


def main() -> None:
    print("二进制 ↔ 十进制 转换器")
    print("  1 - 十进制 → 二进制")
    print("  2 - 二进制 → 十进制")
    print("  q - 退出")
    while True:
        choice = input("\n请选择 [1/2/q]: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            break
        if choice == "1":
            raw = input("请输入十进制整数: ").strip()
            try:
                n = int(raw)
                print(f"二进制: {decimal_to_binary(n)}")
            except ValueError as e:
                print(f"错误: {e}")
        elif choice == "2":
            raw = input("请输入二进制数 (可含 0b 前缀): ").strip()
            try:
                n = binary_to_decimal(raw)
                print(f"十进制: {n}")
            except ValueError as e:
                print(f"错误: {e}")
        else:
            print("无效选项，请输入 1、2 或 q")


if __name__ == "__main__":
    main()
