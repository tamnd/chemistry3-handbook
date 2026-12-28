---
title: Xuống thang
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/02-down-the-ladder.md
source_hash: 976b6d1a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chỗ đứng trong dãy {#sec:rsp-place-on-ladder}

Hãy lấy cái thang của Chương 4 (@fig:nad-ladder), và chỉ nhìn bốn bậc: NAD ở −0,32 V, Q ở +0,07 V, cytochrome *c* ở +0,25 V và oxygen ở +0,82 V [@wikipediahalfreactions2026; @sarewicz2021; @wikipediacytochromec2026]. Bây giờ hãy đặt các cỗ máy vào *giữa* các bậc.

::: figure fig:rsp-ladder {fig=b2-10-ladder-with-pumps width=1}
Chuỗi hô hấp trên cái thang. Mỗi cỗ máy lớn đứng ở một cú rơi giữa hai bậc. Các dấu cộng màu cam là những proton mà nó nâng qua tường cho mỗi cặp electron.
:::

Đây là bức hình đáng nhớ nhất (@fig:rsp-ladder). Phức hệ I là bước từ NADH đến Q. Phức hệ III là bước từ Q đến cytochrome *c*. Phức hệ IV là bước từ cytochrome *c* đến oxygen. Thứ tự của chuỗi là thứ tự trên cái thang, còn *độ cao* của một cú rơi cho biết có thể lấy ra bao nhiêu công từ nó.

::: example ex:rsp-three-falls (Ba cú rơi)
Với hai electron của một NADH, ba cú rơi đáng giá bao nhiêu?

*Lời giải.* Theo @eq:nad-volts-to-kilojoules:

| Cỗ máy | Từ | Đến | Cú rơi | Giá trị cho 2 electron |
| --- | --- | --- | ---: | ---: |
| Phức hệ I | NADH, −0,32 V | Q, +0,07 V | 0,39 V | 75 kJ/mol |
| Phức hệ III | $\ce{QH2}$, +0,07 V | cytochrome *c*, +0,25 V | 0,18 V | 35 kJ/mol |
| Phức hệ IV | cytochrome *c*, +0,25 V | oxygen, +0,82 V | 0,57 V | 110 kJ/mol |

*Kiểm tra.* Các cú rơi cộng lại là 1,14 V, và các giá trị cộng lại là 220 kJ/mol. Đó là đường đi thẳng từ NADH đến oxygen. Phải như thế thôi, vì một độ cao không phụ thuộc vào các bậc cầu thang.
:::

::: figure fig:rsp-three-falls {fig=b2-10-sizes-of-three-falls width=1}
Ba cú rơi, và bên cạnh là cú rơi nhỏ của Phức hệ II. Mọi giá trị đều là giá trị chuẩn ở pH 7, cho hai electron.
:::

Còn Phức hệ II? Từ succinate (+0,03 V) đến Q (+0,07 V), cú rơi chỉ là 0,04 V. Nó đáng giá 7,7 kJ/mol. Chừng ấy đủ để đi tới, và không đủ cho việc gì khác.

## Dòng điện lớn chừng nào? {#sec:rsp-current}

::: example ex:rsp-current (Dòng điện không có dây)
Người mà chúng tôi tự đặt ra ở Chương 1 dùng 21,7 mol $\ce{O2}$ trong một ngày. Dòng electron đến chỗ oxygen lớn chừng nào, và với 1,14 V thì công suất là bao nhiêu?

*Lời giải.* Mỗi $\ce{O2}$ nhận bốn electron, và một mol electron có điện tích $F$ = 96 485 C. Một ngày có 86 400 s.
$$ I = \frac{\qty{21.7}{} \times 4 \times 96{,}485}{86{,}400} = 97\ \mathrm{A}, \qquad P = 97\ \mathrm{A} \times \qty{1.14}{}\ \mathrm{V} = 110\ \mathrm{W} . $$

*Kiểm tra.* Từ thức ăn, Chương 1 tìm ra 116 W cho cùng người ấy. Hai con số được làm ra theo hai cách, một cách dùng bảng thực phẩm và một cách dùng điện áp. Chúng lệch nhau 5 phần trăm. Số 116 W đếm nhiệt. Số 110 W đếm năng lượng Gibbs, và chỉ trên đoạn đường sau NADH. Chúng tôi cũng đã coi như mọi electron đều đi qua NADH, trong khi một số đi vào ở Q.
:::

Vậy gần như tất cả những gì bạn lấy được từ thức ăn đều đi qua bức tường này. Nó không chảy ở một chỗ. Dòng 97 A trải ra trên mọi ti thể của cơ thể, và ở mỗi cỗ máy riêng lẻ, mỗi giây chỉ có vài electron đi qua (@exr:rsp-how-many-machines).

## Nguyên tử sắt không giữ oxygen {#sec:rsp-haem}

Cytochrome *c* mang electron của mình như thế nào? Bạn đã gặp haem của nó ở Chương 4 (@sec:nad-haem), và gặp haem của máu ở B1 (@sec:hbn-haem). Hãy nhìn chính chỗ ấy.

::: figure fig:rsp-haem-takes-one {fig=b2-10-haem-takes-one width=1}
Haem của cytochrome *c*, vẽ theo vị trí đo được của các nguyên tử (1HRC). Bốn nguyên tử nitơ của vòng giữ sắt. Một histidine giữ nó từ một phía, và một methionine giữ nó từ phía kia.
:::

Chúng tôi đã đo trong cấu trúc này [@bushnell1990]. Bốn nguyên tử nitơ cách sắt 1,95 đến 2,04 Å. Nguyên tử nitơ của histidine 18 cách 2,04 Å, và nguyên tử lưu huỳnh của methionine 80 cách 2,32 Å. Vậy sắt có sáu bạn, và không còn chỗ ngồi nào trống. Một $\ce{O2}$ đi ngang qua sẽ không tìm được chỗ. Trong haemoglobin, chỗ thứ sáu để trống, và $\ce{O2}$ ngồi vào đó.

Vậy là cùng một cái vòng, mà hai công việc. *Một chỗ ngồi trống* làm nên chất mang oxygen. *Không chỗ nào trống* làm nên chất mang electron:

$$ \ce{Fe^3+ + e- <=> Fe^2+} . $$

::: figure fig:rsp-cytochrome-turn {fig=b2-10-cytochrome-c-to-turn width=1 interactive=cytochrome-c-to-turn}
Cytochrome *c* vẽ thành một sợi chỉ, cùng với haem của nó. Trên trang web, bạn xoay được nó. Hãy tìm cái mép của haem đến sát bề mặt: electron ra vào ở đó.
:::

Hãy xoay nó trong @fig:rsp-cytochrome-turn. Haem nằm gọn trong protein, nhưng một mép của nó ra gần đến bề mặt. Vì sao lại ở đó? Một electron nhảy được xa nhất khoảng 14 Å (@sec:nad-how-far). Một haem nằm giữa một quả cầu lớn thì sẽ ngoài tầm với. Cytochrome *c* phải áp cái mép này vào bạn của mình, trước hết ở Phức hệ III rồi ở Phức hệ IV.

## Hơi thở của bạn đi đến đâu {#sec:rsp-breath}

Đây là một câu hỏi rất dễ trượt chân. Bạn hít vào $\ce{O2}$, và bạn thở ra $\ce{CO2}$. *Oxygen mà bạn hít vào có trở thành oxygen trong $\ce{CO2}$ không?*

::: figure fig:rsp-atom-of-breath {fig=b2-10-atom-of-breath width=1}
Hai nguyên tử oxygen được đánh dấu đi vào dưới dạng $\ce{O2}$ và kết thúc trong hai phân tử nước. Các nguyên tử oxygen của $\ce{CO2}$ thì đến từ thức ăn và từ nước.
:::

Không! Hãy đánh dấu trong đầu hai nguyên tử của một $\ce{O2}$ (@fig:rsp-atom-of-breath), rồi đi theo chúng. Ở Phức hệ IV, mỗi nguyên tử nhận hai electron và hai H⁺ rồi trở thành một phân tử *nước*:

$$ \ce{O2 + 4 e- + 4 H+ -> 2 H2O} . $$ {#eq:rsp-oxygen}

Còn $\ce{CO2}$ thì đã được làm ra từ lâu trước đó, trong những căn phòng khác và nhờ những enzyme khác, từ các nguyên tử carbon và oxygen của thức ăn và của nước (Chương 7). Khi oxygen trong hơi thở của bạn vào cuộc, carbon đã đi rồi. Hai chất khí gặp nhau trong phổi, một chất trên đường ra và một chất trên đường vào. Không ở đâu chất này trở thành chất kia.

*Với nguyên tử được đánh dấu, thế đã hết chuyện chưa?* Chưa hẳn. Nước và $\ce{CO2}$ có thể tạo thành carbonic acid rồi lại tách ra. Trong carbonic acid, mọi nguyên tử oxygen đều gắn với một nguyên tử carbon. Vậy về sau, một nguyên tử được đánh dấu có thể chuyển từ nước vào một $\ce{CO2}$. Nhưng khi ấy nó đến từ *nước*, và trước đó nó đã phải đi qua Phức hệ IV.

::: check chk:rsp-falls
@fig:rsp-check-falls có một chuỗi do chúng tôi đặt ra, với ba chất mang X, Y, Z và một bên nhận cuối cùng.

1. Electron đi qua các chất mang theo thứ tự nào?
2. Cú rơi nào lớn nhất?
3. Cả đoạn đường đáng giá bao nhiêu cho hai electron?
4. Có người lấy Y đi. Chất mang nào đầy lên, và chất nào cạn đi?
:::

::: figure fig:rsp-check-falls {fig=b2-10-check-falls width=1}
Dành cho @chk:rsp-falls. Một chuỗi tự đặt ra, trên thang vôn ở pH 7.
:::
