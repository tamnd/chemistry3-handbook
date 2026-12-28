---
title: Tốc độ từ phép đếm
source: content/P6-statistical-thermodynamics/14-rates-from-counting/index.md
source_hash: 722cf006
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con đường núi đi qua một con đèo. Bạn ngồi trên đỉnh với một cái đồng hồ và đếm những người đi sang phía bên kia. Bạn không biết gì về thung lũng, về giày của họ hay về thời tiết. Bạn chỉ thấy hai điều: trên đỉnh đông đến đâu, và người ta đi ở đó nhanh đến đâu. Từ hai điều ấy, bạn nói được mỗi giờ có bao nhiêu người đến thung lũng bên kia.

::: figure fig:top-opening {fig=p6-14-opening-pass-in-the-mountains width=1}
Một con đèo, một vạch trên mặt đất và một cái đồng hồ. Dòng người qua vạch cần hai con số: người ta đứng gần nhau đến đâu, và đi nhanh đến đâu. Hình vẽ minh hoạ.
:::

Có thể đếm một phản ứng hoá học như thế không? Năm 1899, Max Bodenstein đo xem hydrogen iodide (hiđro iotua) vỡ ra nhanh đến đâu, ở chín nhiệt độ từ 283 đến 508 °C [@bodenstein1899]. Hằng số tăng lên 110 000 lần (@fig:top-rates-1899). Ông không biết gì về các mức và các trạng thái. Còn bạn thì đã đếm trạng thái suốt mười ba chương. Chương cuối này đếm chúng ở một nơi mà không phân tử nào ở lại, và lấy được một *tốc độ* từ phép đếm.

::: figure fig:top-rates-1899 {fig=p6-14-rates-of-1899 width=1}
Chín hằng số tốc độ của $\ce{2HI -> H2 + I2}$ [@bodenstein1899], trên thang luỹ thừa của mười. Chấm đầy: số đo. Các con số đã được đổi sang đơn vị của cuốn sách này.
:::

::: figure fig:top-three-views {fig=p6-14-three-views-rate width=1}
Ba cách nhìn một tốc độ. Trái: chất khí trong một bầu thuỷ tinh kín. Giữa: hai phân tử gặp nhau. Phải: ngọn đồi giữa hai thung lũng, với một vạch ở trên đỉnh.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đếm dòng người qua một vạch từ độ đông và tốc độ;
- nói $kT/h$ từ đâu mà ra, và vì sao trong nó không có tên chất nào;
- viết một hằng số tốc độ thành dòng, tỉ phần và cái giá, rồi nói mỗi phần đếm cái gì;
- lấy lại công thức cũ của các quả cầu cứng từ phép đếm, và nói vì sao nó phải ra như thế;
- nhìn một thừa số đo được mà biết đỉnh chặt hay lỏng;
- nói phép đếm sai về phía nào, và ai sửa nó.

## Bạn đã sẵn sàng chưa?

1. Với một nguyên tử bay theo một chiều dọc một chiều dài $L$, $q$ bằng bao nhiêu?
2. Một cặp nguyên tử quay được có $\theta_\mathrm{r} = 9{,}25$ K. Ở 700 K, bao nhiêu trạng thái quay đang mở?
3. Trong hằng số của một cân bằng, chúng ta tính năng lượng của hai vế từ đâu?
4. Hai con đèo có cùng độ cao. Điều gì làm một con đèo nhanh hơn?

Các câu trả lời là: $L/\Lambda$ (@eq:mon-wavelength). Khoảng $700/9{,}25 = 76$ (@law:stp-rotation). Từ cùng một cái sàn chung (@law:keq-ratio). Nhiều trạng thái hơn ở trên đỉnh (@sec:tight-and-loose trong P4).

## Dự đoán

Hai phản ứng trong chất khí có cùng một ngọn đồi. Ở phản ứng thứ nhất, các phân tử chạm nhau thế nào cũng được. Ở phản ứng thứ hai, chúng phải chạm nhau theo đúng một cách. Phản ứng nào nhanh hơn? Bạn thấy điều đó ở phần nào của công thức: ở ngọn đồi, ở $kT/h$, hay ở một phần thứ ba? Hãy viết điều bạn đoán ra giấy rồi mới đọc tiếp.
