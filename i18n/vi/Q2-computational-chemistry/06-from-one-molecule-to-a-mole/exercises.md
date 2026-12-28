---
title: Bài tập
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/exercises.md
source_hash: "9d83dc07"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý tưởng, hoặc số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Nhiệt độ là 298,15 K và áp suất là 1 bar, trừ khi bài tập nói khác. Hãy lấy $R = \qty{8.3145}{J/(mol K)}$, $RT = \qty{2.479}{kJ/mol}$, 207,22 cm⁻¹ cho $kT/hc$, và 0,0119627 kJ/mol cho 1 cm⁻¹. Mọi bài tập đều là làm việc với các con số, và không ai cần đến chất nào cho chúng.

## Những bước đầu tiên

::: exercise exr:ens-zero-water {level=1 kind=computation}
Các sóng điều hoà đo được của nước là 3832, 1649 và 3943 cm⁻¹. Các dải đo được là 3657, 1595 và 3756 cm⁻¹ [@cccbdb2022; @cccbdbfundamentals2022].

- *(a)* Tính năng lượng điểm không từ các sóng điều hoà, theo kJ/mol.
- *(b)* Tính nó từ các dải.
- *(c)* Một chương trình lấy $\tfrac12hc\sum\tilde\nu$ từ các sóng điều hoà của nó thì cho một con số gần (a), dù phương pháp của nó có hoàn hảo. Năng lượng điểm không thật nằm giữa (a) và (b). Chương trình sai nhiều nhất là bao nhiêu?
:::

::: exercise exr:ens-larger-entropy {level=1 kind=context}
Đừng tính. Với mỗi cặp, hãy nói chất khí nào có entropy lớn hơn, và phần nào trong ba phần quyết định.

- *(a)* Nitơ hay carbon monoxide.
- *(b)* Neon hay argon.
- *(c)* Methane hay ethane.
- *(d)* Nước ở 298 K hay hơi nước ở 1000 K, cả hai đều là chất khí ở 1 bar.
:::

::: exercise exr:ens-neon-argon {level=1 kind=estimation}
Một nguyên tử chỉ biết bay. Neon có khối lượng 20,18 u và argon 39,95 u.

- *(a)* Đoán trước đã: entropy của argon lớn hơn của neon 1 %, 5 % hay 50 %?
- *(b)* Tính cả hai bằng @eq:ens-fly-handy.
- *(c)* Các bảng ghi 146,33 và 154,85 J/(mol K) [@cox1989]. Hoá học lượng tử có dính dáng gì đến những con số này?
:::

::: exercise exr:ens-one-litre {level=1 kind=derivation}
Nhiều chương trình cho $G$ ở 1 bar, còn bạn muốn nó ở 1 mol/L.

- *(a)* Chứng tỏ rằng bước ấy là $RT\ln(RTc/p)$ với $c = \qty{1}{mol/L}$ và $p = \qty{1}{bar}$.
- *(b)* Tính nó ở 298,15 K và ở 400 K.
- *(c)* Một sinh viên nói: "Bước này lớn lên theo $T$ vì thừa số $RT$ lớn lên." Chỉ có thế thôi sao?
:::

## Hai ý tưởng cùng lúc

::: exercise exr:ens-ammonia-flat {level=2 kind=derivation}
Ammonia lật được từ trong ra ngoài như một cái ô. Trên đường đi, nó phẳng. Các dải của phân tử gập nằm ở 3337, 950, 3444 (hai lần) và 1627 cm⁻¹ (hai lần) [@cccbdb2022]. Dải ở 950 là chuyển động của cái ô.

- *(a)* Có bao nhiêu cách quay đưa dạng gập về cùng một hình ảnh, và bao nhiêu cách với dạng phẳng? Hãy đếm cả những cách quay cho thấy mặt bên kia.
- *(b)* Điều này thay đổi entropy của chuyển động quay bao nhiêu, và thay đổi $G$ ở 298,15 K bao nhiêu?
- *(c)* Một chương trình tính các sóng của dạng phẳng. Một trong số đó là sóng ảo. Đó là chuyển động nào, và chương trình làm gì với nó?
- *(d)* Tính năng lượng điểm không của dạng gập. Rồi giả sử năm sóng kia ở dạng phẳng cũng y như vậy. Năng lượng điểm không làm ngọn đồi giữa hai thung lũng cao lên hay thấp xuống, và bao nhiêu? Bạn sẽ kiểm tra chữ "giả sử" bằng cách nào?
:::

::: exercise exr:ens-three-temperatures {level=2 kind=computation}
Các bảng có những hằng số sau đây cho phản ứng chuyển hoá CO bằng hơi nước [@janaf1998]. Các con số ở dòng cuối là do chúng tôi nghĩ ra. Chúng đóng vai một phép tính.

| | 500 K | 700 K | 1000 K |
| --- | ---: | ---: | ---: |
| $K_p$ của các bảng | 137,7 | 9,443 | 1,438 |
| $K_p$ của phép tính | 75,5 | 6,81 | 1,275 |

- *(a)* Tính $\Delta G$ của các bảng ở ba nhiệt độ.
- *(b)* Kẻ một đường thẳng qua điểm đầu và điểm cuối. $\Delta H$ và $\Delta S$ của đường này là bao nhiêu? Điểm giữa cách nó bao xa, và vì sao điểm ấy không nằm trên đường?
- *(c)* Tính $\delta$ của @eq:ens-misfit ở ba nhiệt độ.
- *(d)* Phép tính sai ở đâu, ở năng lượng, ở entropy hay ở cả hai? Hãy cho độ lớn của mỗi sai số cùng với dấu của nó.
:::

::: exercise exr:ens-sign-of-state {level=2 kind=derivation views=true}
Trong pha khí, $\ce{A + B -> C}$.

- *Hình vẽ:* vẽ mười A và mười B trong một cái hộp 24,79 lít, rồi vẽ lại trong một cái hộp một lít. Trong hộp nào thì một A và một B gặp nhau thường hơn?
- *Kí hiệu:* viết $\Delta G$ ở 1 mol/L theo $\Delta G$ ở 1 bar. Dùng @eq:ens-litre cho từng chất khí trong ba chất.
- *Đường cong:* phác $G$ của cặp phân tử tự do và của C theo $\ln(1/V)$, từ 24,79 lít đến một lít. Đường nào dốc hơn, và vì sao?
- *(d)* Cả ba con đường phải cho cùng một dấu. Nếu không, hãy tìm ra chỗ sai.
:::

::: exercise exr:ens-odd-wave {level=2 kind=data}
Có người chép tay chín sóng của methane từ một bảng và viết, tính bằng cm⁻¹:

2917; 1534; 1534; 3019; 3019; 3019; 1306; 1306; 130,6

- *(a)* Tìm chỗ sai. Hai điều nào trong danh sách đã làm bạn nhìn ra nó?
- *(b)* Sóng sai này làm gì với năng lượng điểm không?
- *(c)* Nó làm gì với $TS$? Dùng @eq:ens-shake.
- *(d)* Cùng với nhiệt của sóng ấy, là 1,8 kJ/mol, thì $G$ sai bao nhiêu? Một hằng số cho một phản ứng của methane có còn dùng được không?

Các sóng đúng nằm trong bảng các dải đo được [@cccbdbfundamentals2022].
:::

::: figure fig:ens-problem-heavy {fig=q2-06-problem-heavy-hydrogen width=1}
Đường cong điều hoà đo được của $\ce{H2}$ với mức thấp nhất của hydrogen nhẹ, cao hơn đáy 26,3 kJ/mol [@huberherzberg2026]. Mức của hydrogen nặng $\ce{D2}$ cũng thuộc về chính đường cong này.
:::

::: exercise exr:ens-heavy-hydrogen {level=2 kind=computation}
Sóng điều hoà của $\ce{H2}$ là 4401,2 cm⁻¹. Các nguyên tử có khối lượng 1,00783 u với H và 2,01410 u với D.

- *(a)* Tính sóng của $\ce{D2}$ từ cùng độ cong ấy, và năng lượng điểm không của nó.
- *(b)* Ở 0 K, liên kết nào cần nhiều năng lượng hơn để đứt, và nhiều hơn bao nhiêu? Dùng @fig:ens-problem-heavy.
- *(c)* Làm như vậy cho HD. Với $\ce{H2 + D2 -> 2 HD}$, $\Delta E$ là bao nhiêu, và $\Delta E_0$ là bao nhiêu?
- *(d)* Một chương trình có ma trận Hesse của $\ce{H2}$ trong một tệp. Nó cần gì cho $\ce{D2}$, và không cần gì?
:::

::: exercise exr:ens-guess-the-error {level=2 kind=estimation}
Năm sinh viên tính $G$ của nitơ ở 298,15 K và 1 bar, và mỗi người mắc một sơ suất. A quên con số $s = 2$. B quên bậc $pV$. C gõ sóng cao quá 30 cm⁻¹. D lấy 1 atm thay cho 1 bar. E quên năng lượng điểm không.

- *(a)* Đoán trước đã. Hãy xếp năm sơ suất theo độ lớn, không dùng máy tính.
- *(b)* Tính từng sai số của $G$ theo kJ/mol, kèm dấu của nó.
- *(c)* Giả sử một sinh viên mắc cùng sơ suất ấy với cả bốn chất khí của phản ứng chuyển hoá CO. Với A, B và D, sai số của $\Delta G$ lớn bao nhiêu?
- *(d)* Chỗ trượt nào bạn sẽ không nhìn ra ở con số cuối cùng, và làm sao bạn tìm được nó trong kết quả in ra?
:::

## Cho một buổi tối dài

::: exercise exr:ens-spring-limit {level=3 kind=derivation}
Đặt $x = hc\tilde\nu/(kT)$.

- *(a)* Chứng tỏ rằng $S_\mathrm{shake}/R$ tiến đến $1 - \ln x$ khi $x$ nhỏ dần.
- *(b)* Ở 100 cm⁻¹ và 298,15 K, điều này tốt đến đâu? So với @ex:ens-soft.
- *(c)* Với một phân tử thật, một sóng bằng không nghĩa là gì? Hãy nêu hai điều mà một phần của phân tử có thể làm khi không có gì kéo nó về.
- *(d)* Một mol lò xo có $\tilde\nu = 0$ sẽ có entropy vô tận. Vì sao không chất khí nào có entropy như thế?
:::

::: exercise exr:ens-methyl-group {level=3 kind=data}
Chúng tôi đã giải chuyển động quay của một nhóm $\ce{CH3}$ của ethane trong đường cong đo được của nó [@cccbdbrotation2022]. Các mức, tính từ mức thấp nhất, như sau. Những mức cách nhau vài cm⁻¹ được gộp lại.

| mức, cm⁻¹ | 0 | 288 | 545 | 750 | 781 | 884 | 959 | 1101 | 1270 | 1466 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| số trạng thái | 3 | 3 | 3 | 2 | 1 | 1 | 2 | 2 | 2 | 2 |

- *(a)* Tính tổng thống kê ở 298,15 K. Chia nó cho 3, vì một phần ba vòng quay đưa về cùng một hình ảnh.
- *(b)* Tính entropy, $S = R(\ln q + \langle E\rangle/kT)$.
- *(c)* So với một lò xo 289 cm⁻¹, là 6,19 J/(mol K), và với chuyển động quay tự do, là 12,09 J/(mol K). Lựa chọn này tốn bao nhiêu trong $TS$?
- *(d)* Ngọn đồi cao 1024 cm⁻¹. Bạn thấy nó ở chỗ nào trong bảng?
:::

::: exercise exr:ens-hidden-error {level=3 kind=derivation views=true}
Một hằng số tính ra của $\ce{A <=> B}$ khớp với hằng số đo được ở 500 K, đến chữ số cuối cùng. Vậy mà $\Delta E$ cao quá 6,0 kJ/mol.

- *Kí hiệu:* $\Delta S$ phải có sai số nào? Coi nó như nhau ở mọi nhiệt độ.
- *Đường cong:* vẽ $\delta(T)$ của @eq:ens-misfit từ 300 đến 1000 K. Nó cắt số không ở đâu?
- *Hình vẽ:* vẽ hai cầu thang, cái tính ra và cái thật, ở 500 K. Bậc nào che giấu sai số của bậc đầu tiên?
- *(d)* Hằng số sai bao nhiêu lần ở 300 K và ở 1000 K?
- *(e)* Một bài báo thử phương pháp của mình với một hằng số ở một nhiệt độ. Là người đọc bản thảo, bạn nói gì?
:::

::: exercise exr:ens-methods-paragraph {level=3 kind=context}
Đoạn văn này là do chúng tôi nghĩ ra. Không bài báo nào có nó.

"Các cấu trúc được tối ưu hoá bằng B3LYP/6-31G\*. Các tần số điều hoà được tính bằng HF/6-31G\* trên những cấu trúc này, và mọi cấu trúc đều được thấy là cực tiểu. Các năng lượng Gibbs lấy từ năng lượng PBE0/def2-TZVP với các hiệu chỉnh nhiệt ở nhiệt độ phòng. Các tần số thấp được xử lí bằng một hiệu chỉnh giả điều hoà. Sự gắn kết của hai phân tử thuận lợi 3,1 kcal/mol."

- *(a)* Một câu vi phạm một quy tắc của chương này. Câu nào, và chuyện gì hỏng?
- *(b)* Tìm bốn con số hoặc từ bị thiếu mà bạn cần để làm lại công việc này.
- *(c)* Với hai phân tử thành một, con số cuối cùng có thể thay đổi bao nhiêu theo trạng thái chuẩn?
- *(d)* Viết lại đoạn văn để một người lạ làm lại được. Bạn được phép tự nghĩ ra những điều còn thiếu.
:::
