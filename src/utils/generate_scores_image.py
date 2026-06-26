import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def main():
    root = Path(__file__).parent.parent.parent
    report_path = root / "data" / "ragas_report.json"
    output_path = root / "evidence" / "03_ragas_scores.png"
    
    if not report_path.exists():
        print(f"❌ Không tìm thấy file báo cáo tại {report_path}")
        return

    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    v1 = data["prompt_v1_scores"]
    v2 = data["prompt_v2_scores"]

    def get_winner(s1, s2):
        return "← V1" if s1 > s2 else "← V2" if s2 > s1 else " hòa "

    w_faith = get_winner(v1["faithfulness"], v2["faithfulness"])
    w_rel = get_winner(v1["answer_relevancy"], v2["answer_relevancy"])
    w_rec = get_winner(v1["context_recall"], v2["context_recall"])
    w_prec = get_winner(v1["context_precision"], v2["context_precision"])

    max_faith = max(v1["faithfulness"], v2["faithfulness"])
    status_msg = f"✅ Đạt mục tiêu: faithfulness = {max_faith:.4f} >= 0.8" if max_faith >= 0.8 else f"⚠️ Chưa đạt mục tiêu: faithfulness = {max_faith:.4f} < 0.8"

    table_lines = [
        "=================================================================",
        "  Metric                                V1        V2  Winner",
        "=================================================================",
        f"  faithfulness                      {v1['faithfulness']:.4f}    {v2['faithfulness']:.4f}  {w_faith}",
        f"  answer_relevancy                  {v1['answer_relevancy']:.4f}    {v2['answer_relevancy']:.4f}  {w_rel}",
        f"  context_recall                    {v1['context_recall']:.4f}    {v2['context_recall']:.4f}  {w_rec}",
        f"  context_precision                 {v1['context_precision']:.4f}    {v2['context_precision']:.4f}  {w_prec}",
        "=================================================================",
        "",
        f"  {status_msg}",
        "",
        "  [RAGAS Evaluation Results - Day 22 Lab Submission]"
    ]

    # Cấu hình kích thước ảnh và vẽ
    char_w, char_h = 10, 22
    margin_x, margin_y = 30, 30
    cols = max(len(line) for line in table_lines)
    rows = len(table_lines)

    width = cols * char_w + margin_x * 2
    height = rows * char_h + margin_y * 2

    # Tạo ảnh nền tối (dark mode terminal)
    image = Image.new("RGB", (width, height), color="#1e1e1e")
    draw = ImageDraw.Draw(image)

    # Load font DejaVuSansMono
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    try:
        font = ImageFont.truetype(font_path, 16)
    except Exception:
        font = ImageFont.load_default()

    # Vẽ nội dung
    y = margin_y
    for line in table_lines:
        color = "#ffffff"
        if "faithfulness" in line:
            color = "#a6e22e"  # xanh lá dịu
        elif "Winner" in line:
            color = "#66d9ef"  # xanh lam sáng
        elif "==" in line:
            color = "#444444"  # màu xám đường ngăn
        elif "✅" in line:
            color = "#a6e22e"
        elif "⚠️" in line:
            color = "#f92672"  # hồng cảnh báo
        
        draw.text((margin_x, y), line, font=font, fill=color)
        y += char_h

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path)
    print(f"✅ Đã tạo ảnh bảng so sánh kết quả tại: {output_path}")

if __name__ == "__main__":
    main()
