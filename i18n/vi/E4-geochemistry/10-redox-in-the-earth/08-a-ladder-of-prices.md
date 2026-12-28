---
title: Một cái thang giá
source: content/E4-geochemistry/10-redox-in-the-earth/08-a-ladder-of-prices.md
source_hash: "6be3db34"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đây không ai nung chảy đá. Bạn nhận những năng lượng in sẵn, và từ đó bạn dựng cái thang mà các nhà địa chất dùng cho dung nham. Bạn cần một cây bút chì, một tờ giấy kẻ ô và một máy tính bỏ túi.

## Câu hỏi {#sec:rbd-ladder-question}

*Một dòng dung nham ở 1100 °C có log $f_{\ce{O2}} = -9{,}0$. Nó nằm gần cặp khoáng vật nào?*

Các năng lượng là năng lượng Gibbs tạo thành, tính bằng kJ cho một mol khoáng vật, lấy từ [@robie1995]. Theo quy ước, các kim loại và khí $\ce{O2}$ có giá trị không ở mọi nhiệt độ.

| khoáng vật | công thức | 1200 K | 1300 K | 1400 K |
|:--|:--|--:|--:|--:|
| hematite | $\ce{Fe2O3}$ | −513,2 | −488,4 | −463,8 |
| magnetite | $\ce{Fe3O4}$ | −730,4 | −700,4 | −670,6 |
| nickel oxide | $\ce{NiO}$ | −132,4 | −124,0 | −115,7 |
| fayalite | $\ce{Fe2SiO4}$ | −1088,7 | −1056,8 | −1025,2 |
| thạch anh | $\ce{SiO2}$ | −695,4 | −678,1 | −660,9 |
| wüstite | $\ce{Fe_{0.947}O}$ | −185,9 | −179,3 | −172,8 |

Table: Sáu khoáng vật ở ba nhiệt độ. Với thạch anh, bảng vẫn dùng tiếp cùng một dạng ở trên nhiệt độ mà một dạng khác bền hơn. Ở đây điều đó làm thay đổi rất ít.

::: lab lab:rbd-price-ladder (Bốn cặp từ sáu khoáng vật) {kind=data data=mineral-energies}

1. *Đoán trước.* Trong bốn cặp của @sec:rbd-four-pairs, cặp nào sẽ giữ oxygen chặt nhất?
2. *Phương trình.* Viết bốn phương trình, mỗi phương trình có một $\ce{O2}$.
3. *Năng lượng.* Với mỗi cặp, tính $\Delta G^\circ$ ở 1300 K và ở 1400 K: các sản phẩm trừ đi các khoáng vật ở vế trái, mỗi thứ nhân với hệ số của nó.
4. *Logarit.* Chia cho $2{,}303\,RT$. Giá trị này là 24,89 kJ/mol ở 1300 K và 26,80 kJ/mol ở 1400 K.
5. *Vẽ.* Đặt nhiệt độ trên trục ngang từ 1300 đến 1400 K, và logarit trên trục đứng từ −15 đến −3. Nối hai điểm của mỗi cặp bằng một đường thẳng.
6. *Đặt dòng dung nham vào.* 1100 °C là 1373 K. Đánh dấu −9,0 ở đó. Đường nào gần nhất? Dung nham cách đường thạch anh, fayalite và magnetite bao xa?
7. *Độ không đảm bảo.* Bản báo cáo cho sai số từ 0,4 đến 2,1 kJ cho một mol ở 25 °C, và với khoáng vật nóng thì sai số lớn hơn. Hãy dời $\Delta G^\circ$ của cặp nickel đi 4 kJ. Đường của nó dời đi bao xa?

:::

## So sánh {#sec:rbd-ladder-compare}

Hãy làm phần của bạn trước.

| cặp | $\Delta G^\circ$, 1300 K | log $f$ | $\Delta G^\circ$, 1400 K | log $f$ |
|:--|--:|--:|--:|--:|
| hematite, magnetite | −128,8 | −5,18 | −100,4 | −3,75 |
| nickel oxide, nickel | −248,0 | −9,96 | −231,4 | −8,63 |
| thạch anh, fayalite, magnetite | −264,7 | −10,64 | −248,3 | −9,26 |
| wüstite, sắt | −358,6 | −14,41 | −345,6 | −12,89 |

Table: Kết quả của chúng tôi, tính bằng kJ cho một mol $\ce{O2}$, và $f$ tính theo bar.

Ở 1373 K, các đường đứng ở −4,1; −9,0; −9,6 và −13,3. Dung nham nằm trên đường của nickel và oxide của nó, và cao hơn thạch anh, fayalite và magnetite 0,6. Dung nham của một núi lửa phía trên một mảng đang chìm có thể có con số như thế (@sec:rbd-distance).

Vậy có phải trong dung nham có nickel kim loại không? Không. Cặp ấy chỉ là một vạch trên thước. Dung nham có cùng mức giá, và nó giữ giá theo cách của mình, bằng $\ce{Fe^2+}$ và $\ce{Fe^3+}$ trong khối nóng chảy.

Độ không đảm bảo 4 kJ dời đường đi 0,15. Vậy chữ số đầu tiên sau dấu phẩy chỉ tin được trong khoảng một hoặc hai đơn vị, còn thứ tự của các cặp thì chắc chắn.

## Thay đổi một thứ {#sec:rbd-ladder-change}

Một khối nóng chảy khác cũng có −9,0, nhưng ở 1000 °C. Nó bị oxi hoá nhiều hơn hay ít hơn khối thứ nhất? Hãy dùng khoảng cách chứ không dùng con số.
