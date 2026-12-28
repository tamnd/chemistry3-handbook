---
title: Bài tập
source: content/Q2-computational-chemistry/04-finding-the-minimum/exercises.md
source_hash: "aa3cca7e"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Dùng 1 bohr = 52,918 pm và 1 $E_\mathrm{h}$ = 2625,5 kJ/mol. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:min-one-step {level=1 kind=computation}
Bạn đứng ở (0,500; 0,500) trên mặt thử. Độ cao là −35,63, và các độ dốc là $g_x = 164{,}2$ và $g_y = 138{,}9$.

- *(a)* Bước đi về hướng nào: sang phải hay sang trái, lên hay xuống trên bản đồ?
- *(b)* Bạn đứng ở đâu sau một bước với thừa số 0,0002?
- *(c)* Độ cao sẽ giảm bao nhiêu? Ở chỗ mới, chương trình cho −44,28.
- *(d)* Từ chỗ xuất phát, bạn phải đi về hướng nào để lúc đầu độ cao không đổi?
:::

::: exercise exr:min-count-directions {level=1 kind=derivation}
Một hình dạng gồm $N$ nguyên tử có $3N - 6$ số tự do, và một hình dạng nằm trên một đường thẳng có $3N - 5$.

- *(a)* Nói trong một câu cho mỗi số: số 3, chữ $N$ và số 6 từ đâu ra.
- *(b)* Đếm các số tự do của $\ce{H2O}$, $\ce{CO2}$, $\ce{CH4}$, ethanol $\ce{C2H5OH}$ và alanine $\ce{C3H7NO2}$.
- *(c)* Một phân tử hai nguyên tử: công thức nào trong hai công thức là đúng, và số tự do duy nhất của nó là gì?
- *(d)* Hai phân tử nước tựa vào nhau. Cặp này có bao nhiêu số tự do? Bao nhiêu số trong đó do hai phân tử mang theo, và những số còn lại tả điều gì?
:::

::: exercise exr:min-which-walk {level=1 kind=data}
@fig:min-problem-walks cho thấy ba chuyến đi từ cùng một chỗ xuất phát trên mặt thử. Một chuyến lấy độ dốc nhân một thừa số cố định, một chuyến nhìn dọc theo đường thẳng, và một chuyến học độ cong.

- *(a)* Chuyến nào là chuyến nào? Nêu một lí do cho mỗi chuyến.
- *(b)* Khi đến nơi, chuyến nào trong ba chuyến biết nhiều nhất về thung lũng?
- *(c)* Một người thứ tư nói: "Ở mỗi chỗ, tôi lấy bước của Newton với các độ cong thật." Ở chỗ xuất phát này, bảng độ cong thật có một độ cong dưới không. Chuyện gì có thể xảy ra?
:::

::: figure fig:min-problem-walks {fig=q2-04-problem-which-walk width=1}
Dành cho @exr:min-which-walk. Ba chuyến đi từ (−1,00; 0,80) đến thung lũng bên trái.
:::

::: exercise exr:min-price-by-differences {level=1 kind=estimation}
Alanine có 13 nguyên tử. Giả sử một năng lượng mất 40 giây và tất cả độ dốc cùng nhau mất thêm 40 giây nữa.

- *(a)* Bạn cần bao nhiêu năng lượng để có mọi độ dốc bằng hiệu số, với một điểm ở mỗi bên?
- *(b)* Một bước của chuyến đi mất bao lâu nếu dùng hiệu số, và bao lâu nếu dùng độ dốc của chương trình?
- *(c)* Chuyến đi có 25 bước. So sánh hai cách.
- *(d)* Cuối cùng bạn còn cần bảng mọi độ cong. Hãy làm nó từ hiệu của các *độ dốc*. Việc ấy mất bao lâu, so với chuyến đi?
:::

## Hai ý tưởng, hoặc một đồ thị

::: exercise exr:min-best-factor {level=2 kind=derivation}
Một cái bát có hai độ cong chính, một nhỏ $b_1$ và một lớn $b_2$. Bạn đi với một thừa số cố định $t$.

- *(a)* Bắt đầu từ @eq:min-one-factor và chứng tỏ rằng chuyến đi chỉ đứng yên nếu $t < 2/b_2$.
- *(b)* Mỗi bước nhân hai khoảng cách với $1 - tb_1$ và $1 - tb_2$. Thừa số tốt nhất làm cho hai cái tốt như nhau, một cái mang dấu cộng và cái kia mang dấu trừ. Chứng tỏ rằng đó là $t = 2/(b_1 + b_2)$.
- *(c)* Chứng tỏ rằng khi ấy mỗi bước nhân khoảng cách với $(b_2 - b_1)/(b_2 + b_1)$.
- *(d)* Tính con số này cho thung lũng bên trái (410 và 4068), và cho một phân tử mà kéo giãn cứng gấp 300 lần xoắn. Mỗi trường hợp cần bao nhiêu bước để khoảng cách nhỏ đi 1000 lần?
:::

::: exercise exr:min-bottom-between {level=2 kind=computation}
Một liên kết $\ce{O-H}$ của nước bị kéo giãn. Chương trình cho các độ dốc −0,00773 $E_\mathrm{h}$/bohr ở 94 pm và +0,01523 $E_\mathrm{h}$/bohr ở 96 pm.

- *(a)* Tính độ cong theo $E_\mathrm{h}$/bohr².
- *(b)* Chỗ thấp nhất nằm ở đâu? Trên chính đường cong, nó nằm ở 94,64 pm.
- *(c)* Trong @ex:min-two-slopes, ta đã làm đúng như vậy với 90 và 100 pm và được 95,5 pm. Vì sao giá trị mới tốt hơn?
- *(d)* Các độ dốc ở 100 và 110 pm là 0,0527 và 0,1100. Hãy làm lại với hai số này. Chuyện gì hỏng, và điều đó nói gì về một chuyến đi xuất phát từ xa?
:::

::: exercise exr:min-flat-ammonia {level=2 kind=data}
Một chuyến đi của ammonia bắt đầu với cả bốn nguyên tử trong một mặt phẳng. Nó đứng yên sau bốn lần tính. Danh sách ở điểm kết thúc là −972, 1668, 1668, 3801, 4036 và 4036 cm⁻¹, bằng HF/cc-pVDZ. (Khí này làm bỏng da và mắt và độc khi hít vào [@pubchemammonia2026]. Ở đây nó là một hình dạng trên giấy.)

- *(a)* Số sóng có đúng không? Điểm kết thúc có phải là cực tiểu không?
- *(b)* Hai con số xuất hiện hai lần. Điều đó cho bạn biết gì về hình dạng?
- *(c)* Các nguyên tử làm gì trong chuyển động có dấu trừ? Hãy nghĩ đến một cái ô.
- *(d)* Tiếp theo bạn làm gì, và bạn sẽ tìm được bao nhiêu cực tiểu?
- *(e)* Nước thẳng có hai con số mang dấu trừ, còn ammonia phẳng có một. Điểm kết thúc nào trong hai điểm là con đèo giữa hai thung lũng?
:::

::: exercise exr:min-walk-in-feet {level=2 kind=derivation views=true}
Một cô bạn đo độ dài bằng foot, còn bạn đo bằng bohr. Cả hai xuất phát từ cùng một chỗ trên cùng một vùng đất. Với cô, mọi con số chỉ độ dài đều nhỏ hơn $q$ lần, tức là $x' = x/q$.

- *(a)* Bằng hình: vẽ cùng một thung lũng trên giấy của cô và trên giấy của bạn. *Con số* chỉ độ dốc thay đổi thế nào?
- *(b)* Bằng số: bạn lấy $s = -tg$ với $t = 0{,}5$ theo đơn vị của bạn, còn cô lấy 0,5 theo đơn vị của cô. Chứng tỏ rằng bước của cô, đổi ngược về bohr, dài gấp $q^2$ lần bước của bạn.
- *(c)* Chứng tỏ rằng bước $s = -g/b$ thì như nhau với cả hai người.
- *(d)* Điều gì suy ra cho một phân tử mà một số toạ độ là độ dài và một số khác là góc? Loại chuyến đi nào chịu được một sự pha trộn như thế?
:::

::: exercise exr:min-does-not-settle {level=2 kind=data}
@fig:min-problem-output cho thấy phần cuối của một bản kết quả in ra gồm 60 lần tính. Các con số là do chúng tôi nghĩ ra, cho một phân tử có mạch dài, nhưng kiểu diễn biến này thì hay gặp.

- *(a)* Trong năm cái mốc, những mốc nào đã đạt và những mốc nào chưa?
- *(b)* Tả điều mà chuyến đi đang làm. So với hình của @fig:min-to-and-fro.
- *(c)* Năng lượng thay đổi 0,02 kJ/mol từ lần tính này sang lần sau, khi lên khi xuống. Nêu hai lí do có thể có.
- *(d)* Cô bạn nói: "Thế là đủ tốt rồi. Tôi lấy cấu trúc cuối cùng." Khi nào thì cô đúng, và cô phải làm phép thử nào?
- *(e)* Nêu hai điều bạn sẽ thử trước khi bỏ cuộc.
:::

::: figure fig:min-problem-output {fig=q2-04-problem-an-optimizer-that-fails width=1}
Dành cho @exr:min-does-not-settle. Tám lần cuối trong 60 lần tính. Các con số là do chúng tôi nghĩ ra.
:::

::: exercise exr:min-names-of-a-ring {level=2 kind=context}
Cyclohexane, $\ce{C6H12}$, là một vòng sáu nguyên tử carbon, mỗi nguyên tử có hai nguyên tử hydrogen. (Nó là một chất lỏng dễ bắt lửa [@wikipediacyclohexane2026]. Ở đây nó là một danh sách tên.)

- *(a)* Đếm mọi liên kết, mọi góc và mọi độ xoắn, như trong @ex:min-count-names. Mỗi liên kết $\ce{C-C}$ có ba hàng xóm ở mỗi đầu.
- *(b)* Hình dạng này có bao nhiêu số tự do?
- *(c)* Có thể xoay một mạch sáu nguyên tử carbon quanh một liên kết $\ce{C-C}$ mà không phải thay đổi gì khác. Vì sao trong một vòng thì không được như thế?
- *(d)* Một chương trình đi một bước chỉ đổi một độ xoắn của vòng đi 20° và giữ nguyên mọi tên khác. Nó phải làm gì trước khi có thể đi tiếp?
:::

## Ba sao

::: exercise exr:min-newton-on-a-ridge {level=3 kind=derivation}
Gần một con đèo, vùng đất có dạng $E = -\tfrac12 a x^2 + \tfrac12 b y^2$ với $a$ và $b$ lớn hơn không. Bạn đứng ở $(x, y)$.

- *(a)* Tính bước của Newton. Nó kết thúc ở đâu, dù xuất phát từ đâu?
- *(b)* Cách sửa 1: lấy độ lớn của mỗi độ cong mà bỏ dấu, tức là $|b_i|$ thay cho $b_i$. Bước mới là gì? Nó có đi xuống dốc theo cả hai hướng không?
- *(c)* Cách sửa 2: cộng cùng một số $\lambda$ vào mọi độ cong. $\lambda$ phải lớn ít nhất là bao nhiêu để bước đi xuống dốc?
- *(d)* Bước của cách sửa 2 ra sao khi $\lambda$ lớn gấp một nghìn lần $a$ và $b$? Khi ấy nó là người quen cũ nào?
- *(e)* Bạn đứng đúng ở $x = 0$. Có cách nào trong hai cách sửa giúp được bạn không?
:::

::: exercise exr:min-mean-error {level=3 kind=data}
**Trước hết hãy đoán sai số.** Lấy cột Hartree-Fock trong bảng của @sec:min-of-a-method. Giả sử bạn chưa biết liên kết của $\ce{O2}$. Hãy viết ra phỏng đoán của bạn về sai số của nó.

- *(a)* Lấy sai số trung bình của bảy liên kết kia và báo trước độ dài tính được của $\ce{O2}$. Bạn lệch bao xa?
- *(b)* Làm như thế với $\ce{H2}$: bỏ nó ra, lấy trung bình của các liên kết kia, báo trước. Lần này có lệch ít hơn không?
- *(c)* Xếp tám liên kết thành hai nhóm mà trong mỗi nhóm các sai số giống nhau hơn. Tính chất nào của liên kết tạo ra các nhóm?
- *(d)* Có người hiệu chỉnh mọi độ dài tính được bằng sai số trung bình của một bảng rồi viết "chính xác đến 0,1 pm". Hãy viết một câu tốt hơn, có một con số lấy từ việc bạn làm ở (a) và (b).
- *(e)* Làm lại một lần nữa với cột B3LYP. Ở đó sai số trung bình có ích hơn không?
:::

::: exercise exr:min-ridge-start {level=3 kind=context views=true}
Một vùng đất có hai thung lũng cùng dạng, cái này là ảnh trong gương của cái kia. Bạn xuất phát đúng trên đường ở chính giữa.

- *(a)* Bằng hình: vẽ các mũi tên của lực dọc theo đường này. Chúng có thể chỉ về đâu?
- *(b)* Bằng quy tắc: nói xem vì sao không chuyến đi nào chỉ dùng độ cao và độ dốc có thể rời đường này, dù quy tắc cho bước đi của nó là gì, nếu nó đối xử với trái và phải như nhau.
- *(c)* Trên một máy tính thật, đôi khi sau nhiều bước chuyến đi vẫn rời khỏi đường này. Cú đẩy từ đâu đến? Có phải lúc nào nó cũng về cùng một phía không?
- *(d)* Có người cho chuyến đi chạy mười lần và lần nào cũng được thung lũng bên trái. Anh viết: "Dạng bên trái được ưu tiên." Bạn trả lời thế nào?
:::

::: exercise exr:min-floppy-stop {level=3 kind=estimation}
Một độ xoắn có dạng $E = \tfrac12 B\,(1 - \cos 3\varphi)$ với hàng rào $B$ = 12 kJ/mol. Các nguyên tử quay nằm cách trục 100 pm.

- *(a)* Tính độ cong ở đáy, trước hết theo kJ/mol trên mỗi radian bình phương, rồi theo $E_\mathrm{h}$/bohr². Cung bằng góc nhân 100 pm.
- *(b)* Một chuyến đi dừng lại với độ dốc 0,00045 $E_\mathrm{h}$/bohr dọc theo cung này. Độ xoắn có thể còn cách đáy bao nhiêu độ, và còn lại bao nhiêu năng lượng?
- *(c)* Làm như thế với một độ xoắn mềm hơn, có $B$ = 0,5 kJ/mol. Ở đó parabol còn tốt không?
- *(d)* Bạn muốn độ xoắn đúng đến 1° trong trường hợp thứ hai. Bạn đặt mốc nào cho độ dốc?
:::

::: exercise exr:min-methods-paragraph {level=3 kind=context}
**Đọc đoạn phương pháp.** Đoạn này là do chúng tôi nghĩ ra.

"Cấu trúc của phân tử được tối ưu hoá ở mức B3LYP-D4/def2-TZVP, xuất phát từ hình vẽ. Phép tối ưu hoá đã hội tụ. Các tần số dao động ở mức HF/6-31G* xác nhận cấu trúc là một cực tiểu. Năng lượng tương đối của cấu dạng thứ hai lấy từ phép tối ưu hoá của nó với các tiêu chuẩn lỏng."

- *(a)* Tìm bốn chỗ mà bạn sẽ hỏi các tác giả một câu.
- *(b)* Chỗ nào trong đó có thể làm đổi *hình dạng*, và chỗ nào chỉ làm hỏng phần chứng minh?
- *(c)* Viết lại đoạn này như nó nên có. Hãy tự nghĩ ra những dữ kiện còn thiếu và đánh dấu chúng.
:::
