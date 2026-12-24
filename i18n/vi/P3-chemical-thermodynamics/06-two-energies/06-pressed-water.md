---
title: Entropy của nước bị nén
source: content/P3-chemical-thermodynamics/06-two-energies/06-pressed-water.md
source_hash: 13f2d43d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn tìm các độ biến thiên entropy mà chỉ dùng thể tích. Rồi bạn mở bảng cuối ra và xem mình đi được đến đâu. Bạn cần giấy kẻ ô, một cái thước và một cái máy tính.

## Đoán trước đã

Một mol nước bị nén với áp suất 100 bar ở nhiệt độ không đổi. Nó mất nhiều entropy hơn ở 10 °C hay ở 50 °C? Gấp mấy lần? Hãy viết ra kèm một lí do.

::: lab lab:gib-water-maxwell (Entropy từ năm độ dốc) {kind=data data=water-squeezed}

**Các con số.** Thể tích của một mol nước lỏng, từ bảng hơi nước của NIST [@nistfluid2026].

| $t$, °C | $V$ ở 1 bar, cm³ | $V$ ở 100 bar, cm³ |
| -----: | ------: | ------: |
| 5 | 18,0159 | 17,9296 |
| 15 | 18,0315 | 17,9493 |
| 25 | 18,0686 | 17,9889 |
| 35 | 18,1234 | 18,0449 |
| 45 | 18,1933 | 18,1150 |
| 55 | 18,2768 | 18,1979 |

**Việc của bạn.**

1. **Đường cong.** Vẽ cả hai cột lên @fig:gib-lab-water-paper và kẻ một đường cong trơn qua mỗi cột. Hãy nhìn các độ dốc trước khi tính: chỗ nào dốc nhất, và hai đường cong có song song không?
2. **Độ dốc.** Độ dốc ở 10 °C là hiệu giữa 15 °C và 5 °C, chia cho 10 K. Tính nó ở 10, 20, 30, 40 và 50 °C, cho cả hai áp suất. Rồi lấy trung bình của hai áp suất.
3. **Entropy.** Nhân với $-99$ bar (@eq:gib-maxwell-g). 1 bar nhân với 1 cm³ là 0,1 J. Điền vào trang ở @fig:gib-lab-water-table.
4. **Nhiệt.** Ở 50 °C, bao nhiêu nhiệt đi vào bể?
5. **Một độ dốc sai.** Giả sử một thể tích bị đọc sai 0,001 cm³. Một entropy sẽ thay đổi bao nhiêu?

:::

::: figure fig:gib-lab-water-paper {fig=p3-06-lab-water-paper width=1}
Giấy cho bước đầu tiên. Hai cột có cùng tỉ lệ nhưng khác điểm xuất phát, để bạn so sánh được các độ dốc.
:::

Dừng ở đây cho đến khi trang của bạn đầy.

::: figure fig:gib-lab-water-table {fig=p3-06-lab-water-table width=1}
Một trang cho các con số của bạn. Cột cuối để trống cho đến khi bạn đọc tiếp.
:::

## So sánh

Các độ dốc ở 1 bar là 0,00156; 0,00371; 0,00548; 0,00699 và 0,00835 cm³/K. Ở 100 bar, chúng là 0,00197; 0,00396; 0,00560; 0,00701 và 0,00829 cm³/K. Bảng của NIST in cả entropy. Nó đếm entropy từ nước lỏng ở 0,01 °C, nên ở đây chỉ các hiệu mới có nghĩa:

| $t$, °C | $\Delta S$ từ độ dốc của bạn, J/K | $S$ ở 1 bar, J/K | $S$ ở 100 bar, J/K | $\Delta S$ của bảng, J/K |
| -----: | ------: | ------: | ------: | ------: |
| 10 | −0,0175 | 2,7217 | 2,7039 | −0,0178 |
| 20 | −0,0380 | 5,3409 | 5,3027 | −0,0382 |
| 30 | −0,0548 | 7,8677 | 7,8128 | −0,0549 |
| 40 | −0,0693 | 10,3113 | 10,2419 | −0,0694 |
| 50 | −0,0824 | 12,6786 | 12,5962 | −0,0824 |

Từ 10 °C đến 50 °C, phần mất tăng gấp 4,7 lần. Ở 50 °C, bể nhận $323{,}15\times0{,}0824 = 26{,}6$ J. Một thể tích sai 0,001 cm³ làm một độ dốc thay đổi 0,0001 cm³/K. Trong trung bình của hai áp suất chỉ còn lại một nửa, và nó làm entropy thay đổi 0,0005 J/K. Vậy muốn có entropy từ độ dốc thì phải có thể tích tốt: ở đây năm chữ số không phải là xa xỉ.

## Điều bảng này không nói được {#sec:gib-lab-limits}

Cũng như ở Chương 4, bảng lấy từ một phương trình duy nhất, và phương trình ấy được dựng với bốn hệ thức đã nằm sẵn bên trong. Các phép tính của bạn thử xem hệ thức có đúng trên giấy không, và bạn có dùng được nó không. Chúng không phải là bằng chứng mới rằng thiên nhiên tuân theo hệ thức ấy. Muốn có bằng chứng thì cần hai thí nghiệm riêng biệt, một cái thước và một cái nhiệt kế trên cùng một mẩu vật chất. Joule đã có cả hai (@ex:gib-joule-rubber).
