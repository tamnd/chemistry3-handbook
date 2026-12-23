---
title: Hai lối đi
source: content/P3-chemical-thermodynamics/04-the-one-way-street/07-two-ways-round.md
source_hash: d7b784c2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Ở @ex:one-steam-two-paths, bạn đã phải tin các phép cộng của chúng tôi. Ở đây bạn tự làm chúng, với bảng hơi nước của NIST và một máy tính bỏ túi. Dùng bảng tính trên máy vi tính thì bớt được nửa giờ.

## Đoán trước đã

Một mol hơi nước đi từ 140 °C và 1 bar đến 200 °C và 2 bar. Trên đường A, nó nóng lên trước rồi mới bị nén. Trên đường B, nó bị nén trước. Trên đường nào nó cho đi nhiều nhiệt hơn? Hãy viết ra một phỏng đoán và một lí do.

::: lab lab:one-two-ways-round (Hai lối đi qua bảng hơi nước) {kind=data data=steam-paths}

**Các con số.** $H$ là enthalpy và $U$ là năng lượng của một mol hơi nước, $V$ là thể tích của nó [@nistfluid2026].

| $t$, °C | $H$ ở 1 bar, kJ | $H$ ở 2 bar, kJ |
| -----: | ------: | ------: |
| 140 | 49,663 | 49,512 |
| 160 | 50,378 | 50,256 |
| 180 | 51,090 | 50,990 |
| 200 | 51,802 | 51,717 |

| $p$, bar | $V$ ở 140 °C, L | $V$ ở 200 °C, L |
| -----: | ------: | ------: |
| 1,0 | 34,032 | 39,137 |
| 1,2 | 28,305 | 32,580 |
| 1,4 | 24,214 | 27,896 |
| 1,6 | 21,146 | 24,383 |
| 1,8 | 18,759 | 21,651 |
| 2,0 | 16,849 | 19,465 |

Ở 140 °C, năng lượng $U$ giảm từ 46,260 xuống 46,142 kJ khi áp suất đi từ 1 đến 2 bar. Ở 200 °C, nó giảm từ 47,888 xuống 47,824 kJ.

**Việc của bạn.**

1. **Các chặng nóng lên.** Ở áp suất không đổi, nhiệt là độ biến thiên của $H$. Lấy ba bước 20 K ở 1 bar. Chia nhiệt của mỗi bước cho nhiệt độ ở giữa bước, tính bằng kelvin, rồi cộng lại. Làm tương tự ở 2 bar.
2. **Các chặng nén.** Cộng các dải dưới đường cong của $p$ theo $V$: trung bình của hai áp suất nhân với độ biến thiên của thể tích. 1 bar nhân 1 L là 100 J. Đó là công, và nó đi vào hơi nước.
3. **Nhiệt của chúng.** $q = \Delta U - w$. Chia nó cho nhiệt độ của chặng ấy.
4. **Hai con đường.** Cộng nhiệt của đường A và của đường B. Sau đó cộng các entropy.
5. **Một chặng trong một bước.** Làm chặng nóng lên ở 1 bar trong một bước 60 K, chia cho 443,15 K. Entropy thay đổi bao nhiêu?
6. **Dải rộng hơn.** Làm chặng nén ở 200 °C bằng một dải duy nhất, từ 1 đến 2 bar. Hai tổng của đường A ra sao?

:::

Dừng ở đây cho đến khi trang của bạn kín. @fig:one-lab-steam-table có chỗ cho mọi con số.

::: figure fig:one-lab-steam-table {fig=p3-04-lab-steam-table width=1}
Một trang cho các con số của bạn. Hai ô ở góc dưới bên phải phải giống nhau.
:::

## So sánh

**Các chặng nóng lên.** Ở 1 bar, 715, 712 và 712 J cho 4,834 J/K. Ở 2 bar, 744, 734 và 727 J cho 4,984 J/K.

**Các chặng nén.** Với năm dải, công là 2391 J ở 140 °C và 2737 J ở 200 °C. Các lượng nhiệt là −2509 J và −2801 J, còn các entropy là −6,07 và −5,92 J/K.

**Hai con đường.** Đường A có $2139 - 2801 = \qty{-662}{J}$ và đường B có $2205 - 2509 = \qty{-304}{J}$. Đường A cho đi nhiều nhiệt gấp hơn hai lần. Các entropy là $4{,}83 - 5{,}92 = \qty{-1.09}{J/K}$ và $4{,}98 - 6{,}07 = \qty{-1.09}{J/K}$.

Chính bảng ấy cũng in ra một entropy, 136,33 J/(mol K) lúc đầu và 135,26 lúc cuối. Hiệu của chúng là −1,07. Hai tổng của bạn khớp với nhau tốt hơn là khớp với bảng. Vì sao? Đường cong của $p$ theo $V$ võng xuống như lòng bát, nên mép trên thẳng của mỗi dải nằm cao hơn nó, và công tính ra lớn quá, khoảng 7 J trên mỗi đường. Mười dải của @ex:one-steam-two-paths sửa được gần hết. Khi hai kết quả khớp nhau, chúng vẫn có thể có chung một sai số.

**Các bước lớn.** Chặng nóng lên trong một bước cho 4,827 thay vì 4,834, nên các bước của $T$ hầu như không quan trọng. Chặng nén với một dải cho công 2951 J thay vì 2737, và đường A kết thúc ở −1,54 J/K. Ở đây độ rộng của các dải mới là điều quyết định.

## Điều mà bảng này không nói được {#sec:one-lab-limits}

Bảng này không phải là một danh sách số đo. Nó đến từ một phương trình, và những người lập phương trình ấy đã xây định luật thứ hai vào trong nó. Vậy bạn chưa kiểm tra định luật bằng những phép đo mới. Bạn đã kiểm tra một điều khác: nhiệt và thể tích, hai thứ trông chẳng liên quan gì đến nhau, lại gắn với nhau, và $q/T$ là sợi dây buộc chúng. Muốn thấy phép thử thật, hãy xem phương trình từ đâu ra. Thể tích được đo với áp kế, nhiệt được đo với bộ đốt nóng, trong nhiều phòng thí nghiệm, và *một* hàm khớp với tất cả.
