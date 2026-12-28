---
title: Đó có phải là một cực tiểu không?
source: content/Q2-computational-chemistry/04-finding-the-minimum/05-is-it-a-minimum.md
source_hash: "4c85cc98"
translator: agent:vi-2026-12
reviewed_by: ""
---

Người đi bộ không cảm thấy độ dốc nào nữa. Cô đã đến làng chưa? Có thể cô đã dừng quá sớm, vì mặt đất gần như bằng phẳng. Hoặc cô đang đứng trên một sống núi, đúng trên đường mà từ đó đất đổ xuống cả hai bên. Trong mục này, bạn học cách phân biệt ba trường hợp ấy.

## Khi nào thì dừng {#sec:min-when-to-stop}

Trong máy tính, một độ dốc không bao giờ đúng bằng không. Vì vậy phải có người nói thế nào thì được coi là không. Đây là chuyến đi của phân tử nước xấu trong @fig:min-nine-numbers, do một chương trình tối ưu hoá thật thực hiện. Mọi con số đều từ Hartree-Fock với cc-pVDZ.

| Lần tính | $\ce{O-H}$, pm | Góc | $E$, $E_\mathrm{h}$ | Cao hơn điểm cuối, kJ/mol | Độ dốc lớn nhất, $E_\mathrm{h}$/bohr |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 120,00 | 90,0° | −75,94305 | 220,6 | 0,19558 |
| 2 | 104,49 | 92,7° | −76,00796 | 50,1 | 0,12752 |
| 3 | 81,84 | 114,3° | −75,97803 | 128,7 | 0,26459 |
| 4 | 92,80 | 113,0° | −76,02474 | 6,1 | 0,04180 |
| 5 | 94,10 | 99,4° | −76,02616 | 2,3 | 0,01368 |
| 6 | 94,31 | 104,9° | −76,02703 | 0,06 | 0,00483 |
| 7 | 94,53 | 104,7° | −76,02705 | 0,01 | 0,00140 |
| 8 | 94,63 | 104,6° | −76,02705 | 0,00 | 0,00001 |
| 9 | 94,63 | 104,6° | −76,02705 | 0,00 | 0,00000 |

Hãy đọc nó như một câu chuyện. Bước thứ hai quá dài. Các liên kết từ quá dài thành quá ngắn hẳn, và năng lượng *tăng* 79 kJ/mol. Chương trình so điều đó với lời hứa của nó và thu nhỏ vòng tròn tin cậy. Nó cũng học được rất nhiều về độ cứng của liên kết. Từ đó trở đi mọi việc diễn ra nhanh.

Hãy nhìn cả những dòng cuối. Năng lượng đứng yên trước, rồi đến độ dài, rồi đến góc. Đó không phải là tình cờ. Ở đáy một thung lũng, mặt đất bằng phẳng, nên một sai số về vị trí hầu như không hiện ra ở độ cao. Năng lượng đã đứng yên không chứng minh rằng hình dạng cũng đã đứng yên.

::: definition def:min-convergence (Tiêu chuẩn hội tụ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **tiêu chuẩn hội tụ** là cái mốc mà dưới đó một con số được coi là không. Một lần tối ưu hoá đã hội tụ khi các độ dốc, bước cuối cùng và thay đổi cuối cùng của năng lượng đều nằm dưới mốc của mình.
:::

Chương trình đã làm ra bảng này đòi hỏi năm cái mốc cùng một lúc: thay đổi của năng lượng dưới 0,000001 $E_\mathrm{h}$, độ dốc lớn nhất dưới 0,00045 và độ dốc trung bình dưới 0,0003 $E_\mathrm{h}$/bohr, bước lớn nhất của một nguyên tử dưới 0,18 pm và bước trung bình dưới 0,12 pm [@geometricdocs2026]. Nhiều chương trình khác có những cái mốc cùng cỡ.

::: figure fig:min-when-to-stop {fig=q2-04-when-to-stop width=1}
Chuyến đi của nước, từng lần tính một. Độ dốc lớn nhất và thay đổi của năng lượng tụt xuống dưới mốc của mình, mỗi thứ vào một lúc.
:::

::: example ex:min-left-over (Còn lại bao nhiêu?)
*Một chuyến đi dừng lại với độ dốc $g$ theo một hướng có độ cong $b$. Đáy còn cách bao xa, và thấp hơn bao nhiêu?*

*Từ bước của Newton.* Đáy ở cách đó một đoạn $g/b$, và phần năng lượng cao hơn đáy là diện tích của một tam giác nhỏ, $\tfrac{1}{2} g \times g/b$:
$$ \Delta x = \frac{g}{b}, \qquad \Delta E = \frac{g^2}{2b}. $$ {#eq:min-left-over}

*Một hướng cứng.* Liên kết $\ce{O-H}$ của nước có độ cong gần 0,62 $E_\mathrm{h}$/bohr². Với độ dốc đúng bằng mốc, 0,00045, đáy còn cách 0,0007 bohr. Đó là 0,04 pm, và sẽ không bao giờ có ai đo được khoảng ấy.

*Một hướng mềm.* Hai phân tử tựa vào nhau, hay một mạch dài, có những hướng với độ cong 0,001 hoặc nhỏ hơn. Cũng độ dốc ấy để bạn lại ở cách đáy 0,45 bohr, tức là 24 pm. Năng lượng sai $0{,}00045^2/0{,}002 = 0{,}0001$ $E_\mathrm{h}$, tức là 0,3 kJ/mol.

*So sánh.* Cùng một cái mốc thì nghiêm với một liên kết cứng và lỏng với một chỗ tựa mềm.
:::

Vậy các mốc của một chương trình là tốt cho những phân tử nhỏ và cứng. Với một phân tử lỏng lẻo, hãy hạ chúng xuống mười lần rồi xem hình dạng có dời đi không. @fig:min-too-early cho thấy một cái mốc lỏng có thể gây ra chuyện gì.

::: figure fig:min-too-early {fig=q2-04-stopped-too-early width=1}
Ethanol đi trong toạ độ thường $x$, $y$ và $z$, HF/STO-3G, chúng tôi tự tính. Với các mốc cho độ dốc và cho bước đi rộng gấp chừng sáu lần, chuyến đi sẽ kết thúc sau 9 lần tính, cao hơn 0,7 kJ/mol so với chỗ nó đến được sau 37 lần.
:::

## Một phân tử trên sống núi {#sec:min-straight-water}

Ở đầu chương, bạn đã viết ra một chữ cái. Đây là điều chương trình đã làm với phân tử thẳng.

| Lần tính | $\ce{O-H}$, pm | Góc | $E$, $E_\mathrm{h}$ | Độ dốc lớn nhất, $E_\mathrm{h}$/bohr |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 95,00 | 180,0° | −75,96982 | 0,03057 |
| 2 | 92,20 | 180,0° | −75,97129 | 0,00383 |
| 3 | 92,51 | 180,0° | −75,97131 | 0,00034 |
| 4 | 92,48 | 180,0° | −75,97131 | 0,00000 |

Bốn lần tính, đạt cả năm cái mốc, và dòng thông báo ở cuối nói rằng chuyến đi đã hội tụ. Phân tử vẫn thẳng. Đáp án là B. Còn năng lượng của nó là −75,97131 $E_\mathrm{h}$, tức là *cao hơn* phân tử gập 146 kJ/mol.

::: figure fig:min-straight-water {fig=q2-04-straight-water-stays width=1}
Lúc xuất phát và lúc kết thúc của phân tử thẳng. Không có lực nào chỉ sang bên. Hai mũi tên cho thấy chuyển động sẽ dẫn xuống dưới.
:::

Vì sao nó không gập lại? Hãy hỏi: gập về hướng nào? Một phân tử thẳng có thể gập lên hay xuống, ra trước hay ra sau, và mọi hướng đều tốt như nhau. Không hướng nào có lí do hơn hướng nào, nên lực sang bên đúng bằng không. Phân tử đứng trên đường sống núi như một cây bút chì dựng trên đầu nhọn. Chương trình không thấy độ dốc nào, và chuyến đi kết thúc.

Đây là một cái bẫy chung. Nếu chỗ xuất phát có một sự đối xứng thì các lực cũng có đúng sự đối xứng ấy, và chuyến đi giữ nó đến cuối. Ammonia xuất phát phẳng thì ở lại phẳng, một vòng xuất phát phẳng thì ở lại phẳng. Khí ammonia làm bỏng da và mắt và độc khi hít vào [@pubchemammonia2026], còn ở đây nó chỉ là một hình dạng.

::: misconception mis:min-small-forces (Lực nhỏ thì chứng minh được cực tiểu)
"Mọi lực đều bằng không, vậy phân tử đã tìm được hình dạng của mình." Nghe có lí, vì một quả bóng nằm yên thường nằm trong một chỗ trũng. Nhưng các lực cũng bằng không trên một con đèo và trên một cái đỉnh. Phân tử nước thẳng của @sec:min-straight-water có các lực dưới 0,00001 và cao hơn 146 kJ/mol so với mức đúng. Chúng tôi cho rằng ai mới chỉ thấy những chuyến đi kết thúc tốt đẹp đều sẽ mắc lỗi này. Chúng tôi không tìm thấy nghiên cứu nào về nó.
:::

## Mọi độ cong đều hướng lên {#sec:min-all-up}

Độ dốc không phân biệt được chỗ trũng với sống núi. Các độ cong thì được (@fig:min-bowl-ridge-top). Bạn đã biết quy tắc cho hai hướng từ tập F1 (@thm:var-bowl-or-pass). Với nhiều hướng thì cũng vậy, và các hướng chính của ma trận Hesse làm công việc này: theo mỗi hướng ấy, mặt đất cong lên hoặc cong xuống, và không hướng nào lẫn với hướng nào.

::: figure fig:min-bowl-ridge-top {fig=q2-04-bowl-ridge-top width=1}
Ba vùng đất có độ dốc bằng không ở chính giữa. Bên trái, mọi hướng đều đi lên. Ở giữa, một hướng đi xuống. Bên phải, cả hai đều đi xuống.
:::

::: definition def:min-minimum (Cực tiểu) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một hình dạng là một *cực tiểu* của năng lượng nếu mọi độ dốc bằng không và mọi độ cong theo các hướng chính lớn hơn không. Không tính các chuyển động của cả phân tử: ba phép dời, và ba phép quay, hoặc hai với một phân tử thẳng.
:::

Vì sao bỏ chúng ra? Nếu cả phân tử bay đi hay quay, năng lượng của nó không đổi chút nào. Các hướng này lúc nào cũng phẳng và không nói gì về hình dạng. Vậy $N$ nguyên tử có $3N - 6$ hướng đáng kể, và một phân tử thẳng có $3N - 5$. Với nước gập là ba, với nước thẳng là bốn.

Các chương trình không in ra chính các độ cong. Chúng chia độ cong cho các khối lượng và cho kết quả dưới dạng số sóng của một dao động, vì lò xo và khối lượng cùng nhau định ra nhịp đung đưa (@def:eig-mode). Với phép thử này, chỉ có dấu là quan trọng. Nếu độ cong nhỏ hơn không thì căn bậc hai của nó không có trong các số thông thường. Khi ấy các chương trình in số sóng với một dấu trừ, hoặc với chữ i, viết tắt của "imaginary" (ảo).

::: figure fig:min-list-of-waves {fig=q2-04-list-of-waves-as-a-test width=1}
Số sóng của ba điểm kết thúc, tính bằng cm⁻¹. HF/cc-pVDZ, chúng tôi tự tính. Nước gập không có số nào dưới không, ammonia phẳng có một, và nước thẳng có hai.
:::

::: example ex:min-test-of-water (Hai danh sách)
*Cả hai chuyến đi của nước đều kết thúc với các lực gần bằng không. Điểm kết thúc nào là cực tiểu?*

*Điểm kết thúc gập.* Chương trình liệt kê 1776, 4113 và 4212 cm⁻¹. Ba con số cho $3 \times 3 - 6 = 3$ hướng, và tất cả đều lớn hơn không. Đó là một cực tiểu.

*Điểm kết thúc thẳng.* Danh sách là −1769, −1769, 4285 và 4702 cm⁻¹. Bốn con số cho $3 \times 3 - 5 = 4$ hướng, và hai con số có dấu trừ. Đó không phải là cực tiểu. Theo hai hướng, mặt đất đi xuống, và cả hai dốc như nhau. Đó là cú gập lên xuống và cú gập ra trước ra sau.

*So với một phân tử thật.* Phổ của nước có 1595, 3657 và 3756 cm⁻¹ [@cccbdb2022]. Danh sách của điểm kết thúc gập cao hơn 11 đến 13 phần trăm. Chương 6 nói vì sao, và người ta làm gì với chuyện đó.
:::

Phép kiểm tra này có cái giá của nó. Nó cần mọi độ cong, và thường tốn hơn cả chuyến đi. Dù vậy, cứ làm nó. Một cấu trúc không có phép kiểm tra này chỉ là một lời khẳng định suông.

## Đẩy nó xuống {#sec:min-push}

Bạn làm gì với một phân tử nằm trên sống núi? Bạn đẩy nó, như đẩy một cây bút chì. Đổi góc từ 180° thành 179° rồi bắt đầu lại.

::: figure fig:min-push {fig=q2-04-push-it-off-the-ridge width=1 interactive=push-it-off-the-ridge}
Đường xuống sau một cú đẩy một độ. Góc và năng lượng theo số thứ tự của lần tính. Trên màn hình, bạn đi dọc theo chuyến đi và thấy phân tử ở từng bước.
:::

Một độ là đủ. Lúc đầu gần như không có gì xảy ra. Chương trình bận với các liên kết, và góc chỉ dời đi một độ. Rồi độ gập tăng gấp đôi ở mỗi bước: 2, 4, 8, 16, 31 và 57 độ so với đường thẳng. Sau mười ba lần tính, phân tử giống hệt phân tử đã xuất phát ở dạng gập, đến 0,001 kJ/mol. Trên một sống núi, độ dốc lớn dần khi bạn rời xa nó, nên mỗi bước có thể dài chừng bằng cả quãng đường trước đó.

Trong danh sách của một điểm kết thúc tồi, chương trình còn in ra các nguyên tử chuyển động *thế nào* trong cú đung đưa có dấu trừ. Đó là hướng để đẩy. Vậy có thể viết cách sửa ra giấy.

::: algorithm alg:min-test (Chứng minh điểm kết thúc)
1. Để chuyến đi hội tụ.
2. Tính các số sóng ở điểm kết thúc, bằng cùng phương pháp và cùng bộ hàm.
3. Đếm chúng. Phải có $3N - 6$ số, hoặc $3N - 5$ nếu phân tử thẳng.
4. Nếu tất cả lớn hơn không, hãy viết vào sổ "cực tiểu, không có số sóng ảo", và ghi số thấp nhất.
5. Nếu có một số mang dấu trừ, hãy dời mọi nguyên tử một chút theo chuyển động của nó và bắt đầu lại từ quy tắc 1.
:::

Quy tắc 2 có một cạnh sắc. Các độ cong gắn với một chỗ bằng phẳng. Nếu bạn tính chúng bằng một phương pháp khác thì chỗ ấy không bằng phẳng đối với phương pháp mới, và danh sách chẳng nói lên bao nhiêu.

::: check chk:min-is-it
1. Trong bốn danh sách của @fig:min-check-minimum, danh sách nào thuộc về một cực tiểu?
2. Một chuyến đi đã hội tụ. Số sóng thấp nhất là −15 cm⁻¹, và mọi số khác đều trên 200. Hãy nêu hai lí do có thể có.
3. Vì sao một phân tử thẳng có nhiều hơn một phân tử gập cùng số nguyên tử một hướng?
4. Một đồng nghiệp cho phân tử nào cũng xuất phát từ một hình vẽ đối xứng "để đỡ mất thời gian". Bạn nói gì với anh ấy?
:::

::: figure fig:min-check-minimum {fig=q2-04-check-minimum-or-not width=1}
Điểm kết thúc của bốn chuyến đi và danh sách số sóng, tính bằng cm⁻¹, in ra cho mỗi chuyến. Các danh sách là do chúng tôi nghĩ ra.
:::
