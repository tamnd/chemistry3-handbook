---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/01-hello-water/exercises.md
source_hash: ea7e51cd
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được các bài từ 1 đến 14 và bài 16 bằng bút chì, và không bài nào cần máy tính. Các khối lượng tính bằng g/mol: H 1,008; C 12,011; N 14,007; O 15,999; Na 22,990; Mg 24,305; Al 26,982; P 30,974; S 32,06; Cl 35,45; K 39,098; Ca 40,078; Fe 55,845; Co 58,933; Cu 63,546. Các công thức ở đây là để đọc và đếm, và không bài nào là kế hoạch để làm gì đó với một chất.

## Những bước đầu tiên

::: exercise exr:hlo-read-eight-lines {level=1 kind=computation}
@fig:hlo-problem-loop có một chương trình tám dòng.

(a) Nó in ra gì? Hãy đi qua vòng lặp từng kí tự một, và ghi lại `n`.

(b) Với `CH3COOH` thì nó in ra gì?

(c) Một người bạn nói: "Nó đếm số nguyên tố." Bạn ấy nói có đúng không? Hãy nói trong một câu chương trình đếm cái gì.
:::

::: figure fig:hlo-problem-loop {fig=f5-01-problem-read-loop width=0.85}
Dùng cho @exr:hlo-read-eight-lines. Dòng có `range` đi qua lần lượt từng kí tự của dòng chữ và gọi mỗi kí tự là `r`.
:::

::: exercise exr:hlo-three-salts {level=1 kind=computation}
Với mỗi công thức, hãy vẽ chồng danh sách sau từng bước, rồi tính khối lượng mol.

(a) $\ce{K2CO3}$ (b) $\ce{(NH4)2SO4}$ (c) $\ce{Ca3(PO4)2}$
:::

::: exercise exr:hlo-count-bytes {level=1 kind=computation}
Mỗi dòng chữ có bao nhiêu kí tự và bao nhiêu byte? Chữ cái tiếng Anh, chữ số, dấu ngoặc và dấu cách có một byte, còn dấu chấm giữa dòng và dấu ° có hai.

(a) `Fe2O3` (b) `MgSO4·7H2O` (c) `KAl(SO4)2·12H2O` (d) `25 °C`
:::

::: exercise exr:hlo-which-is-legal {level=1 kind=context views=true}
Đây là năm cái nhãn mà ai đó đã gõ: `MgCl2`, `MgCL2`, `CaOH)2`, `CaOH2`, `He(LiNe)2`.

(a) Chương trình của chúng ta từ chối những nhãn nào, và ở vị trí nào?

(b) `CaOH2` đáng lẽ là vôi tôi. Chương trình đọc nó mà không nói một lời. Nó đếm những nguyên tử nào, và in ra khối lượng nào?

(c) Hãy vẽ các ion trong một đơn vị $\ce{Ca(OH)2}$. Rồi thử vẽ như vậy cho dòng chữ `CaOH2`. Điện tích có chỗ nào không ổn?

(d) Nhìn chất bột trắng trong lọ, bạn có thấy hai dòng chữ ấy khác nhau không? Vậy thì ai phải tìm ra lỗi?
:::

## Thêm một ý nữa

::: exercise exr:hlo-largest-ten {level=2 kind=estimation}
Một công thức đếm được nhiều nhất bao nhiêu nguyên tử, nếu dòng chữ của nó chỉ có mười kí tự?

(a) Chương trình của chúng ta nhận các số có nhiều nhất sáu chữ số. Hãy thử các dạng `(H99...)99...` với tất cả mười kí tự. Các chữ số nên đứng ở đâu để số đếm lớn nhất?

(b) Nếu không có giới hạn sáu chữ số thì một công thức không ngoặc đếm được nhiều hơn. Đó là công thức nào?

(c) Một hạt muối ăn nhỏ nặng khoảng 0,1 mg. Hãy ước lượng số ion của nó, với 58,44 g/mol và $6{,}0 \times 10^{23}$ cho mỗi mol. Công thức mười kí tự lớn nhất có đến gần số ấy không?
:::

::: exercise exr:hlo-square-brackets {level=2 kind=context}
Công thức trong @fig:hlo-problem-square thuộc về một phức chất của cobalt. Ngoặc vuông giữ kim loại cùng với mọi thứ liên kết với nó.

(a) Trong sáu quy tắc, những quy tắc nào phải đổi để chương trình đọc được công thức này? Hãy viết các câu mới.

(b) Có người gõ `[Co(NH3]6)Cl3`. Với các quy tắc mới của bạn, chương trình có nhận ra không? Nếu không, nó phải ghi lại điều gì khi một dấu ngoặc mở ra?

(c) Tính khối lượng mol.
:::

::: figure fig:hlo-problem-square {fig=f5-01-problem-square-brackets width=0.9}
Dùng cho @exr:hlo-square-brackets. Cùng một công thức, viết thành dòng chữ và vẽ thành hộp trong hộp.
:::

::: exercise exr:hlo-charges {level=2 kind=derivation}
Chương trình của chúng ta không đọc điện tích. Hãy thêm điện tích vào, lấy ion sulfate $\ce{SO4^2-}$ làm ví dụ.

(a) Có người đề nghị gõ `SO42-`. Trước khi gặp dấu trừ, chương trình đếm được những gì? Vì sao không quy tắc nào cứu được cách viết này?

(b) Vì vậy chúng ta đặt một dấu trước điện tích: `SO4^2-`. Hãy viết một quy tắc cho `^`. Nó được đứng ở đâu, sau nó là gì, và cái gì vào hộp nào? Đừng quên `Na^+`.

(c) Hai electron thêm vào làm cho ion nặng hơn các nguyên tử của nó một chút. Một mol electron nặng 0,000549 g. Chữ số thập phân thứ ba của khối lượng mol có thay đổi không?
:::

::: exercise exr:hlo-off-by-seventeen {level=2 kind=data}
Một đồng nghiệp tự viết chương trình của mình. Anh ấy so nó với nhãn trên bốn cái chai. Các con số được tính riêng cho bài này.

| Công thức | Chương trình của anh ấy (g/mol) | Nhãn (g/mol) |
| ---------- | --: | --: |
| `NaOH` | 39,997 | 39,997 |
| `Mg(OH)2` | 41,312 | 58,319 |
| `Ca(OH)2` | 57,085 | 74,092 |
| `Al(OH)3` | 43,989 | 78,003 |

(a) Tính các hiệu số. Chúng có điểm gì chung?

(b) Chương trình của anh ấy vi phạm quy tắc nào?

(c) Hãy nói trước nó in ra gì cho $\ce{(NH4)2SO4}$. Đáp số đúng là 132,134.

(d) Anh ấy nói: "Hôm qua hai chai đều đúng, vậy chương trình tốt." Những công thức nào thì lúc nào cũng ra đúng?
:::

::: exercise exr:hlo-ten-labels {level=2 kind=data}
Mười cái nhãn này nằm trong tệp `examples/F5/data/01-ten-labels.txt`. Chúng tôi bịa ra chúng, và có hai nhãn không đọc được.

```text
H2O               MgSO4·7H2O
NaCl              Ca(OH2
C12H22O11         KAl(SO4)2·12H2O
NaHC03            CuSO4·5H2O
CaCO3
CH3COOH
```

(a) Tìm cả hai. Cho biết vị trí, và nói đã gặp gì và đáng lẽ phải là gì.

(b) Một trong hai lỗi rất khó thấy. Làm sao nó lọt vào danh sách được, và vì sao người gõ không nhận ra?

(c) Một chương trình quá dễ dãi đọc `03` thành số 3. Với cái nhãn này, nó đếm những nguyên tử nào, và in ra khối lượng nào? Hãy so với số đúng là 84,006.
:::

::: exercise exr:hlo-smallest-counterexample {level=2 kind=context views=true}
Ba chương trình, mỗi chương trình có một quy tắc sai:

- *A.* Con số đếm nguyên tử đứng trước nó, kể cả khi đứng sau dấu ngoặc.
- *B.* Kí hiệu có một chữ cái. Chữ thường thì bị bỏ qua.
- *C.* Vòng lặp dừng sớm một vị trí, như trong @sec:hlo-slip.

(a) Với mỗi quy tắc, hãy tìm dòng chữ ngắn nhất làm cho chương trình trả lời sai hoặc không trả lời được. Nó không nhất thiết phải là một chất có thật.

(b) Bây giờ, với mỗi quy tắc, hãy tìm một chất có thật làm lộ ra lỗi.

(c) Lấy A với $\ce{Ca(OH)2}$. Hãy vẽ những hạt mà chương trình sai tin là có, và vẽ bên cạnh những hạt đúng. Bạn sẽ thấy lỗi ở khối lượng, ở hình vẽ hay ở chất bột?
:::

## Xa hơn một bước

::: exercise exr:hlo-grammar {level=3 kind=derivation}
Mọi công thức mà chương trình của chúng ta đọc được đều gói gọn trong ba dòng. Hãy đọc "→" là "gồm có"; phần trong ⟨ ⟩ có thể bỏ đi, và dấu sao nghĩa là "bao nhiêu lần tuỳ ý". Các từ tiếng Anh trong đó là *formula* (công thức), *group* (nhóm), *part* (phần), *symbol* (kí hiệu), *number* (số), *dot* (dấu chấm) và *or* (hoặc).

```text
formula → group ( dot ⟨number⟩ group )*
group   → part ( part )*
part    → symbol ⟨number⟩   or   "(" group ")" ⟨number⟩
```

(a) Hãy chỉ ra `Ca(OH)2` được dựng lên như thế nào. Bắt đầu với "formula", và mỗi lần thay một từ.

(b) Dòng nào từ chối từng cái sau đây: `Ca()2`, `·H2O`, `2H2O`, `Ca(OH·H2O)`?

(c) Ở dòng thứ ba, trong một phần có một nhóm, mà một nhóm lại gồm các phần. Vậy các dòng gọi nhau thành vòng tròn. Trên bàn của bạn trong @lab:hlo-be-the-parser, thứ gì có mặt là do vòng tròn này?

(d) Hãy sửa các dòng để cả ngoặc vuông cũng được dùng, mỗi loại đi với loại của mình.
:::

::: exercise exr:hlo-share-of-water {level=3 kind=computation}
Chương trình cho bạn khối lượng mol. Nó cần thêm gì để cho bạn phần trăm nước trong một muối ngậm nước?

(a) Hãy viết một công thức nấu ăn gọi chương trình hai lần, một lần với cả công thức và một lần với muối không có nước. Hãy làm với phèn xanh.

(b) Làm như vậy với $\ce{MgSO4.7H2O}$ và $\ce{Na2SO4.10H2O}$. Chương trình in ra 246,466 và 322,186; với các muối không có nước, nó in ra 120,361 và 142,036.

(c) Một máy đo báo rằng một mẫu phèn xanh đã mất 28,9 phần trăm khối lượng. Bao nhiêu trong số năm phân tử nước đã rời đi? Còn lại công thức nào?
:::

::: exercise exr:hlo-not-whole {level=3 kind=context}
Trong @sec:sal-not-whole bạn đã gặp những tinh thể iron oxide (sắt oxit) có vài chỗ bỏ trống. Khi ấy công thức chẳng hạn là $\mathrm{Fe_{0.94}O}$.

(a) Chương trình của chúng ta nói gì với `Fe0.94O`? Đó có phải là lỗi của chương trình không?

(b) Bây giờ các số đếm nằm trong loại hộp nào, và bạn sẽ cần loại nào?

(c) Hãy viết một quy tắc 3 mới đọc được những số như vậy. Tính khối lượng mol.

(d) Người ta cũng hay gõ dấu chấm câu thay cho dấu chấm của muối ngậm nước, như trong `CuSO4.5H2O`. Hãy tìm một dòng chữ đọc được theo hai cách, nếu chương trình của bạn cho phép cả hai. Bạn quyết định thế nào?
:::

::: exercise exr:hlo-parser-backwards {level=3 kind=derivation}
Bây giờ đi chiều ngược lại: từ danh sách nguyên tử đến công thức. Hầu hết các cơ sở dữ liệu viết các nguyên tố theo một thứ tự cố định, thứ tự Hill (@def:sym-hill). Carbon đứng đầu, hydrogen thứ hai, rồi đến tất cả các nguyên tố khác theo bảng chữ cái. Nếu không có carbon thì tất cả, kể cả hydrogen, đều xếp theo bảng chữ cái.

(a) Viết công thức cho các danh sách sau: C 2, H 4, O 2. H 8, N 2, O 4, S 1. Ca 1, O 2, H 2.

(b) Viết các quy tắc cho một chương trình trong nhiều nhất sáu dòng. Khi nào bạn viết con số, và khi nào không?

(c) Bạn cho `CH3COOH` đi qua bộ phân tích cú pháp, rồi đi ngược lại qua chương trình mới của bạn. Cái gì hiện ra? Dọc đường đã mất gì?

(d) Từ $\ce{C2H4O2}$, một chương trình có tìm lại được đó là chất nào không?
:::

::: exercise exr:hlo-four-characters {level=3 kind=estimation}
Có bao nhiêu dòng chữ bốn kí tự là công thức mà chương trình của chúng ta đọc được? Hãy bỏ qua dấu ngoặc và dấu chấm. Khi ấy có 62 kí tự: 26 chữ hoa, 26 chữ thường và 10 chữ số. Trong 118 nguyên tố, 14 nguyên tố có kí hiệu một chữ cái, và 104 nguyên tố có kí hiệu hai chữ cái.

(a) Từ 62 kí tự, bạn tạo được bao nhiêu dòng chữ bốn kí tự?

(b) Hãy đếm những công thức chỉ gồm chữ cái. Có ba kiểu: bốn kí hiệu một chữ, hai kí hiệu hai chữ, và một kí hiệu hai chữ cùng hai kí hiệu một chữ. Kiểu cuối cùng xếp được theo bao nhiêu thứ tự?

(c) Tính cả chữ số thì có tất cả 310 004 công thức. Chúng tôi đếm bằng một chương trình. Đó là bao nhiêu phần của tất cả các dòng chữ?

(d) Một con mèo đi qua bàn phím và gõ bốn trong số 62 kí tự. Khả năng chương trình không thấy gì sai là bao nhiêu? Vì sao một người đang mệt lại nguy hiểm hơn con mèo?
:::

::: exercise exr:hlo-kind-to-everybody {level=3 kind=computation}
Một đồng nghiệp muốn tử tế với những người gõ `nacl`. Trước hết, chương trình của anh ấy đổi mọi chữ cái thành chữ hoa. Rồi nó đi từ trái sang phải. Nếu hai chữ cái tiếp theo ghép lại là kí hiệu của một nguyên tố, chữ hoa hay chữ thường cũng được, thì nó lấy cả hai. Nếu không, nó lấy một.

(a) Hãy làm bằng tay cho `NaCl`, `KOH`, `CO2`, `CaCO3` và `HF`. Với những chất nào thì ra đúng danh sách?

(b) Chương trình của anh ấy in ra khối lượng nào cho $\ce{CaCO3}$, và khối lượng nào cho $\ce{CO2}$? Các số đúng là 100,086 và 44,009.

(c) Anh ấy nói: "Vậy tôi thử các kí hiệu một chữ trước." Bây giờ chuyện gì xảy ra với `NaCl`?

(d) Đảo thứ tự hai câu hỏi thế nào cũng không cứu được chương trình của anh ấy. Vì sao? Hãy sửa nó bằng một thay đổi, và nói nó nên làm gì với `nacl`.
:::
