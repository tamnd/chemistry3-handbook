---
title: Chất nào trong hai chất?
source: content/Q2-computational-chemistry/10-spectra-from-a-file/06-which-of-the-two.md
source_hash: "5f639dc0"
translator: agent:vi-2026-12
reviewed_by: ""
---

Lại một cái chai mất nhãn. Lần này bạn có hai vạch carbon đo được, 58,28 và 18,41 ppm, và hai ứng viên có công thức $\ce{C2H6O}$. (Đó là các vạch của ethanol ở Mục 4. Ta làm như không biết điều ấy.) Với cả hai, bạn đã có các độ chuyển dịch tính được. Làm sao đi từ các con số đến một quyết định, và bạn viết gì vào bản báo cáo?

## Đếm trước, rồi mới tính {#sec:irn-count-first}

Dimethyl ether có hai nhóm CH₃ mà một tấm gương đặt trùng lên nhau. Dù bằng phương pháp nào, nó cũng có *một* vạch carbon. Cái chai có hai. Vụ án khép lại, và chẳng cần máy tính nào.

Đây không phải là một câu đùa giễu máy tính. Đếm vạch là phép thử mạnh nhất mà bạn có, vì nó không có sai số tính bằng ppm. Hãy luôn làm việc đó trước. Các con số tính được bắt đầu ở chỗ việc đếm kết thúc: với hai ứng viên có cùng số vạch, hoặc với câu hỏi vạch nào thuộc về nguyên tử nào.

## Sai số trên các phân tử đã biết {#sec:irn-known-errors}

Một độ lệch 3 ppm là nhiều hay ít? Nhìn vào độ lệch thì không nói được. Bạn cần biết cách tính của mình sai bao nhiêu khi cấu trúc là *đúng*. Điều đó bạn tìm được với những phân tử đã biết cấu trúc.

::: algorithm alg:irn-decide (Phân xử giữa các ứng viên)
1. Định ra cách làm: phương pháp, bộ hàm, chất chuẩn hay đường thẳng, và danh sách những gì bạn bỏ ra.
2. Dùng cách làm này cho những phân tử đã biết. Ghi lại các độ lệch và độ phân tán $s$ của chúng.
3. Đếm số vạch của mỗi ứng viên. Gạch đi những ứng viên có số vạch sai.
4. Tính độ chuyển dịch của các ứng viên còn lại, và ghép chúng với các vạch đo được theo thứ tự lớn nhỏ.
5. So các độ lệch của mỗi ứng viên với $s$.
6. Nếu một ứng viên có độ lệch như các phân tử đã biết, còn các ứng viên khác lệch nhiều hơn hẳn, hãy nêu tên nó. Nếu hai ứng viên cùng khớp, hãy nói rằng cách làm này không phân xử được.
:::

Ở bước 2, mười ba nguyên tử của Mục 4 sẽ dùng được. Các độ chắn của chúng tôi cho chúng còn chưa đến (@rem:irn-shifts-to-come), nên trong mục này độ phân tán $s$ vẫn là một chữ cái.

Bước 2 có một cái bẫy. Đường thẳng được khớp với chính mười ba nguyên tử này, nên nó phải khớp tốt với chúng thôi. Độ phân tán ngay thẳng đến từ những nguyên tử mà đường thẳng chưa thấy. Vậy hãy lấy một phân tử ra, khớp đường thẳng với các phân tử còn lại, rồi dự báo phân tử đã lấy ra. Làm như thế lần lượt với từng phân tử.

## Hai ứng viên và một độ phân tán {#sec:irn-two-misfits}

Bây giờ hãy làm bài toán khó hơn, và quên việc đếm đi. Propane cũng có hai vạch carbon. Giả sử có người đề nghị ethanol và propane cho cái chai. Ở đây ngay cả các vạch đo được của propane cũng giúp ta: chúng đứng ở 16,37 và 16,63 ppm. Một phép tính hoàn hảo cho propane sẽ lệch khỏi vạch 58,28 đến 42 ppm.

Vậy hãy viết các độ lệch của mỗi ứng viên cạnh độ phân tán $s$. Nếu $s$ là vài ppm thì một độ lệch 42 nằm tít bên ngoài, và chỉ một vạch là đủ để gạch propane đi. Vạch ở 18,41 chẳng giúp gì: propane chỉ lệch khỏi nó 2 ppm. *Vạch phân xử là vạch mà ở đó các ứng viên khác nhau, y như với các dải.*

Ta có thể chắc hơn câu "nó khớp tốt hơn" bao nhiêu? Có thể biến các độ lệch thành tỉ lệ khả năng, và A2 chỉ ra cách làm (@sec:wrg-odds). Một cách nổi tiếng mang tên DP4 [@smithgoodman2010]. Nó cho mỗi ứng viên một xác suất. Những người làm ra một dạng mới hơn của nó nói rõ con số này giả định điều gì: *một trong các ứng viên là ứng viên đúng* [@howarth2020]. Nếu cấu trúc thật không có trong danh sách của bạn thì cấu trúc sai khá nhất vẫn nhận 99 % của nó.

## Một trường hợp còn bỏ ngỏ {#sec:irn-open-case}

Hai vạch đo được của propane chỉ cách nhau 0,26 ppm. Vạch nào thuộc về các nhóm CH₃, vạch nào thuộc về nhóm CH₂? Trong bài báo, các nhóm CH₃ có vạch ở 16,63 [@fulmer2010]. Bạn có tìm ra điều này từ một phép tính được không?

Hãy so khoảng cách ấy với độ phân tán. Nếu cách làm của bạn lệch 1 ppm trên các phân tử đã biết thì nó không phân biệt được hai vạch khác nhau một phần tư số ấy. Có khi các vạch tính được lại ra đúng thứ tự. Đó là may mắn, và bạn không thể biết được điều đó.

Một phương pháp tốt hơn có phân xử được không? Có thể, với nhiều công sức hơn hẳn. Nhưng hãy nhìn con đường kia: diện tích của các vạch, hoặc một thí nghiệm đếm số nguyên tử hydrogen trên mỗi nguyên tử carbon, giải quyết xong trong vài phút (@def:cnm-dept). *Khi hai câu trả lời khác nhau ít hơn độ phân tán, hãy đổi câu hỏi hoặc đổi thiết bị.* Đừng tính mãi cho đến khi một con số rơi về phía mà bạn thích.

## Câu văn cho bản báo cáo {#sec:irn-sentence}

Một quyết định kết thúc bằng một câu trong bản báo cáo. @fig:irn-sentence có một câu tốt và một câu kém.

::: figure fig:irn-sentence {fig=q2-10-sentence-for-the-report width=1}
Hai câu về cùng một phép tính.
:::

Câu tốt có gì mà câu kém không có? Nó nêu phương pháp, bộ hàm và cách đi đến độ chuyển dịch. Nó nói cách này sai bao nhiêu trên các phân tử đã biết. Nó cho độ lệch của *từng* ứng viên. Và nó nói kẻ thắng đã thắng trước danh sách nào.

Bạn làm được như thế cho hai cái chai của chương này. Đây là câu của chúng tôi, trong chừng mực hôm nay viết được:

> "Chúng tôi so các màng với các sóng từ B3LYP/6-31G*, nhân với 0,960, với các vạch rộng 40 cm⁻¹, từ 700 đến 1600 cm⁻¹. Chai A có độ giống nhau 0,68 với dimethyl ether và 0,20 với ethanol dạng anti. Chai B có 0,29 và 0,32. Vậy phép tính nêu được tên chai A và để ngỏ chai B. Chúng tôi chưa so ethanol dạng gauche bằng phương pháp này, và chưa so chất nào khác. Các dải đo được của những phân tử đơn lẻ cho chai B cái tên ethanol."

Câu ấy để ngỏ chai B, có đáng tiếc không? Không. Bây giờ bạn thấy được cái tên nào dựa trên con số nào (@sec:irn-score-limits).

## Tin được đến đâu {#sec:irn-trust}

Trong chương này, sau mỗi lần sửa còn lại những gì?

- *Các sóng.* Với B3LYP/6-31G* và hệ số tốt nhất của chính nó, sáu dải của formaldehyde còn các độ lệch đến 26 cm⁻¹. Với hệ số 0,960 lấy từ nhiều phân tử thì đến 32. Hartree-Fock và PBE để lại đến 37 sau hệ số riêng của chúng. Trong @lab:irn-four-unknowns, độ lệch lớn nhất của một vạch mạnh là 39 ở một màng, và ở đó các vạch của nhóm O-H không được tính vào. Tất cả các phân tử này đều nhỏ.
- *Các cường độ.* Tốt cho câu hỏi mạnh, vừa hay yếu. Không dùng để tính lượng.
- *Các độ chuyển dịch của carbon.* Chúng tôi chưa đưa ra được một độ phân tán của chính mình (@rem:irn-shifts-to-come). Đừng tin một độ chuyển dịch tính được mà không ai cho bạn biết độ phân tán trên các phân tử đã biết.
- *Các proton gắn với oxygen.* Đừng so chúng.
- *Hai ứng viên.* Nếu các vạch tính được của chúng khác nhau ít hơn độ phân tán thì phép tính không phân xử.
- *Một hệ số hay một đường thẳng* thuộc về một phương pháp, một bộ hàm, và những phân tử giống các phân tử đã dùng để khớp. Một danh sách nhiều hệ số có trong bài báo của Scott và Radom [@scottradom1996]; một bài tổng quan về các độ chuyển dịch tính được là bài của Lodewyk, Siebert và Tantillo [@lodewyktantillo2012]. Chúng tôi chưa mở hai bài này.

::: check chk:irn-decide
@fig:irn-check-decide có ba trường hợp. Ở mỗi trường hợp, hai ứng viên A và B có một độ lệch, và vùng xám cho thấy độ phân tán của phương pháp trên các phân tử đã biết. Ở trường hợp nào bạn nêu được một tên, ở trường hợp nào không nêu được tên nào, và ở trường hợp nào bạn nên tìm một ứng viên thứ ba?
:::

::: figure fig:irn-check-decide {fig=q2-10-check-decide-or-not width=1}
Ba trường hợp, do chúng tôi nghĩ ra cho trang này.
:::
