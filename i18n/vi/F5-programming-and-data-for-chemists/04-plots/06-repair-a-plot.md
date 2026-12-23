---
title: Sửa một đồ thị
source: content/F5-programming-and-data-for-chemists/04-plots/06-repair-a-plot.md
source_hash: 94e4a6c4
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một đồ thị nằm trong ngăn kéo. Không ai biết ai đã vẽ nó. Dữ liệu phía sau nó thì tốt, ai cũng lấy được, và bạn đang có trong tay. Bạn cứu được nó không?

## Đồ thị trong ngăn kéo {#sec:plt-drawer}

**Chưa có người nào làm thử.** Một chương trình đã làm các bước trên máy tính, từng dòng một. Các khoảng cách cho cây thước là do tính ra. Chưa có người nào tìm lỗi trong đồ thị này hay vẽ đồ thị mới ra giấy giúp chúng tôi.

**Câu hỏi.** Trong năm phút, trước khi đọc tiếp, bạn tìm được bao nhiêu lỗi?

::: figure fig:plt-bad {fig=f5-04-bad-plot-from-the-drawer width=1}
Đồ thị trong ngăn kéo. Chúng tôi vẽ nó cho cuốn sách này, với những lỗi bạn đã gặp trong chương. Các vạch nhỏ trên đường cong là bịa ra.
:::

Điều nó phải cho thấy là một chuyện chậm rãi và lớn lao. Từ năm 1991, mỗi tháng hai lần, người ta lấy không khí vào bình thuỷ tinh trên Mauna Loa, một ngọn núi ở Hawaii. Một phòng thí nghiệm đo xem ở đó có bao nhiêu oxygen so với nitrogen [@scripps2026]. Than, dầu và khí đốt khi cháy thì lấy oxygen, vì thế mỗi năm oxygen lại ít đi một chút. Đơn vị là *per meg*. −100 per meg nghĩa là cứ một triệu phân tử oxygen thì mất 100 phân tử, so với một bình không khí từ những năm 1980.

Hãy ghi lại điều bạn đoán trước khi bắt đầu: ______ lỗi.

:::: lab lab:plt-repair-a-plot (Oxygen của ba mươi lăm năm) {kind=data data=scripps-o2-mlo}

1. Lấy năm phút và một cây bút chì. Hãy viết mỗi lỗi của @fig:plt-bad trên một dòng riêng: cái gì sai, và vì nó người ta sẽ tin nhầm điều gì.
2. Viết ra chữ cho cả hai trục, có đơn vị.
3. Chọn cửa sổ. Những năm nào, và những con số nào? Có lí do gì để cần số không không?
4. Chọn vạch chia bằng @alg:plt-ticks, nhiều nhất 8 vạch cho mỗi trục.

**Với máy tính.**

5. Mở `examples/F5/cmd/04-oxygen/main.go` và tìm những dòng này. So chúng với lựa chọn của bạn, rồi đưa lựa chọn của bạn vào.

```go file=examples/F5/cmd/04-oxygen/main.go region=plot
p := plot.Plot{
    X: years, Y: oxygen,
    XWords: "year", YWords: "change of O₂/N₂, in per meg",
    Left: 1990, Right: 2026, Bottom: -900, Top: 0,
}
```

6. Từ thư mục `examples`, hãy chạy chương trình rồi mở tệp mới `oxygen.svg` bằng trình duyệt: `go run ./F5/cmd/04-oxygen ../data/P2/scripps-o2-mlo/extract/yearly.csv > oxygen.svg`.

**Trên giấy, với cây thước.**

5. Lấy một tờ giấy kẻ ô. Vẽ trục năm dài 18 cm, từ 1990 đến 2026, vậy 1 cm là hai năm. Vẽ trục kia cao 18 cm, từ 0 ở trên cùng đến −900 ở dưới cùng, vậy 1 cm là 50 per meg.
6. Đánh dấu mười một điểm của bảng. Hãy tự tính hai vị trí đầu bằng @eq:plt-scale, trước khi nhìn vào hai cột cuối.

::::

| Năm | Oxygen, theo per meg | Từ mép trái, theo cm | Dưới số không, theo cm |
| --: | --: | --: | --: |
| 1994 | −150,7 | 2,0 | 3,0 |
| 1997 | −207,3 | 3,5 | 4,1 |
| 2000 | −252,7 | 5,0 | 5,1 |
| 2003 | −317,3 | 6,5 | 6,3 |
| 2006 | −377,1 | 8,0 | 7,5 |
| 2009 | −438,9 | 9,5 | 8,8 |
| 2012 | −510,7 | 11,0 | 10,2 |
| 2015 | −579,9 | 12,5 | 11,6 |
| 2018 | −668,6 | 14,0 | 13,4 |
| 2021 | −736,0 | 15,5 | 14,7 |
| 2024 | −817,1 | 17,0 | 16,3 |

**Điều bạn nên tìm thấy.** Chúng tôi đã cài bảy lỗi vào đồ thị, và @fig:plt-seven nêu đủ cả bảy. Nếu bạn tìm được lỗi thứ tám thì càng hay.

::: figure fig:plt-seven {fig=f5-04-lab-seven-faults width=1}
Bảy lỗi, mỗi lỗi làm gì với mắt người xem, và cách sửa.
:::

Tệ nhất là lỗi thứ hai và lỗi thứ bảy. Vì trục bị lộn ngược nên một sự mất đi trông như một sự tăng lên. Còn ai đoán ra được rằng mười bốn năm đã bị bỏ ra ngoài? Đây là đồ thị sau khi sửa:

::: figure fig:plt-repaired {fig=f5-04-repaired-plot width=1}
Trung bình hằng năm của đủ 35 năm, từ 1991 đến 2025, ở Mauna Loa [@scripps2026]. Nguồn không cho độ không đảm bảo của chúng. Trong các năm 1991, 1992 và 2023 chỉ có 7, 9 và 8 tháng có số đo, và nguồn đã lấp các chỗ trống bằng một đường cong trơn.
:::

Năm nào trong số này oxygen cũng giảm, và bây giờ nó giảm nhanh hơn lúc đầu. Trong đồ thị đầu tiên, bạn không thấy được cả hai điều ấy. Hãy nhìn cả những gì chú thích nói. Đồ thị không có vạch nhỏ nào, vì nguồn không cho độ không đảm bảo, và chúng tôi không bịa ra. Và có ba điểm dựa trên ít tháng hơn các điểm khác. Chú thích là chỗ dành cho những gì một điểm không cho thấy được.

**Không thành công?** Nếu chương trình báo có một điểm nằm ngoài cửa sổ thì nó đang làm đúng việc của mình: cửa sổ của bạn bỏ sót dữ liệu. Hãy mở cửa sổ rộng hơn, hoặc nói trong chú thích bạn đã bỏ gì ra và vì sao. Nếu trình duyệt không hiện gì, hãy mở `oxygen.svg` như một tệp chữ. Tệp có bắt đầu bằng `<svg` không? Nếu nó rỗng thì chương trình đã in một thông báo ra màn hình thay vào đó. Trên giấy, các điểm phải nằm trên một đường hơi cong xuống dưới. Nếu có điểm nào nhảy ra ngoài, hãy tính lại vị trí của nó.

**Đổi một thứ.** Hãy đặt `Left` bằng 2005, như trong đồ thị hỏng, rồi chạy chương trình. Nó từ chối, và nêu tên điểm đầu tiên sẽ bị mất: `point 1, x = 1991 and y = -108.5, lies outside the window`. Giờ hãy nghĩ đến chương trình đã vẽ ra đồ thị trong ngăn kéo. Nó đã nói gì?

## Ai đã đọc nó? {#sec:plt-second-person}

Bạn đã vẽ đồ thị, và bạn biết nó phải nói gì. Chính vì vậy bạn không phải là người thích hợp để xét nó. Bạn thấy điều bạn định nói.

Hãy đưa nó cho một người khác mà không giải thích lời nào. Hỏi ba câu: "Bạn thấy gì? Trên các trục có gì? Các vạch nhỏ là gì?" Đừng giúp. Người bạn ấy dừng lại ở đâu thì đồ thị có lỗ hổng ở đó. Phép thử này tốn hai phút, và không chương trình nào làm thay bạn được.
