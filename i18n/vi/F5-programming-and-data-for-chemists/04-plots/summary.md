---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/04-plots/summary.md
source_hash: fcb1a5e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cột có con số 102 và 100, và một cột cao gấp đôi cột kia. Không ai viết sai con số nào. @fig:plt-summary có những câu cần hỏi trước khi một đồ thị rời bàn của bạn.

::: figure fig:plt-summary {fig=f5-04-summary-plots width=1}
Tám dòng để đi qua trước khi bạn gửi một đồ thị. Chương trình giúp được bạn ở bảy dòng đầu, còn dòng cuối thì chỉ có một con người.
:::

1. *Đồ thị là một quy tắc.* Trên trang giấy, một con số đi được cùng một phần đường như trên trục của nó (@der:plt-scale). Quy tắc có bốn đầu, và có người đã chọn chúng.
2. *Vạch chia là để đếm.* Hãy lấy những bước bằng 1, 2 hoặc 5 lần một luỹ thừa của mười, và viết đại lượng cùng đơn vị bằng chữ (@alg:plt-ticks).
3. *Cột là một chiều dài, còn điểm là một vị trí.* Cột phải bắt đầu ở số không (@law:plt-bar-from-zero). Điểm thì không cần. Khi có ít số đo, hãy vẽ ra từng số.
4. *Một vạch nhỏ cần có câu của nó.* Nó có thể là độ phân tán, độ không đảm bảo của trung bình hoặc một khoảng tin cậy. Hãy nói nó là cái nào, và có bao nhiêu số đo (@sec:plt-three-bars).
5. *Các màu phải khác nhau về độ sáng.* Khi ấy chúng còn lại với những đôi mắt khác và với máy in đen trắng (@def:plt-lightness). Điều gì cũng nói hai lần: bằng một màu, và bằng một chữ cái hay một kiểu nét.

## Công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ------------------------ | ------------------------ | ------------------------ |
| $p = a + \dfrac{v - \text{lo}}{\text{hi} - \text{lo}}(b - a)$ | đi từ một con số đến vị trí của nó trên trang | khi $\text{lo} = \text{hi}$; trên trục logarit, hãy lấy các logarit |
| $v = \text{lo} + \dfrac{p - a}{b - a}(\text{hi} - \text{lo})$ | đi từ một vị trí về lại con số, để đọc một đồ thị cũ | ở mức nhỏ hơn một điểm ảnh, nó không nói gì |
| $\dfrac{h - f}{l - f}$ | cột của $h$ dài gấp mấy lần cột kia, khi trục bắt đầu ở $f$ | nó chỉ là tỉ số thật khi $f = 0$ |
| $s$, $\ s/\sqrt{n}$, $\ t\,s/\sqrt{n}$ | ba thanh ở trung bình của $n$ số đo | với hai hoặc ba số đo; khi ấy hãy vẽ các điểm |
| $116\sqrt[3]{Y} - 16$ | độ sáng, từ phần $Y$ của ánh sáng đầy đủ | gần màu đen, khi $Y < 0{,}009$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $\text{lo}$, $\text{hi}$ | các con số ở hai đầu của trục, theo đơn vị của đại lượng | @sec:plt-share |
| $a$, $b$ | vị trí của hai đầu ấy trên trang, theo điểm ảnh | @sec:plt-share |
| $s$ | độ lệch chuẩn của các số đo, theo đơn vị của chúng | @sec:plt-three-bars |
| $t$ | hệ số cho khoảng tin cậy 95 phần trăm, bằng 2,26 với mười số đo | @sec:plt-three-bars |
| $Y$ | phần của ánh sáng đầy đủ mà một màu cho, không có đơn vị | @sec:plt-lightness |
| `func(float64) float64` | một hàm nhận một số và trả về một số | @sec:plt-scale-go |
| `io.Writer` | thứ nhận những gì được viết ra: màn hình, tệp, bài kiểm thử | @sec:plt-picture |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa mới trả lời. Trong ngoặc là mục để bạn quay về.

1. Trên một trục từ 0 đến 60 s, giữa điểm ảnh 60 và điểm ảnh 460, 24 s nằm ở đâu? (@sec:plt-share)
2. Vì sao vạch chia theo bước 1, 2 và 5 tốt hơn vạch chia theo bước 3? (@sec:plt-ticks-two)
3. Đồ thị nào cần số không, và đồ thị nào không cần? (@sec:plt-bar)
4. Một vạch nhỏ ở trung bình có thể là ba thứ nào? (@sec:plt-three-bars)
5. Cầu vồng làm gì với một ngọn đồi thoai thoải? (@sec:plt-rainbow)
6. Bạn làm thế nào để biết một đồ thị có hiểu được không? (@sec:plt-second-person)
