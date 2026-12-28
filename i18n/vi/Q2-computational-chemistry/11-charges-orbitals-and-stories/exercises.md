---
title: Bài tập
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/exercises.md
source_hash: "d4c211e8"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy 1 D bằng 20,82 $e$ pm, nên một điện tích nguyên tố đi qua 100 pm tạo ra 4,803 D. Nếu một bài không nói gì, điện tích tính theo đơn vị $e$, và các con số của chính chúng tôi là từ B3LYP ở cực tiểu của B3LYP/6-31G*. Các bài 2, 4, 7 và 10 có những con số do chúng tôi nghĩ ra, và có nói rõ như vậy.

::: exercise exr:chg-share-by-halves {level=1 kind=computation}
Hai nguyên tử, mỗi nguyên tử góp một electron. Hai electron ở trong orbital $0{,}50\,\phi_1 + 0{,}70\,\phi_2$, và độ xen phủ là $S = 0{,}40$.

*(a)* Chuẩn lớn bao nhiêu?

*(b)* Theo lối chia đôi, mỗi nguyên tử được bao nhiêu electron? Đó là những điện tích nào?

*(c)* Bây giờ hãy chia phần xen phủ theo tỉ lệ của những gì mỗi nguyên tử đã có. Điều gì thay đổi?

*(d)* Có người nói: "Điện tích thứ hai lớn hơn, vậy đó mới là điện tích thật." Bạn trả lời thế nào?
:::

::: exercise exr:chg-two-sets-one-arrow {level=1 kind=computation}
Formaldehyde là một chất khí độc và có thể gây ung thư [@nciformaldehyde2024]. Chúng ta chỉ cần nó trên giấy. Mọi nguyên tử của nó nằm trong một mặt phẳng. Dọc theo đường giữa, carbon ở 0, oxygen ở 120,6 pm và cả hai nguyên tử hydrogen ở −59 pm. Hai quy tắc *do chúng tôi nghĩ ra* cho các điện tích sau:

| Quy tắc | C | O | mỗi H |
| --- | ---: | ---: | ---: |
| thứ nhất | +0,10 | −0,30 | +0,10 |
| thứ hai | +0,50 | −0,50 | 0 |

*(a)* Hãy kiểm tra tổng của mỗi hàng. Tính cả hai moment lưỡng cực.

*(b)* Giá trị đo được là 2,33 D [@cccbdbdipoles2022]. Quy tắc nào trong hai quy tắc đến gần hơn?

*(c)* Hãy giữ các nguyên tử hydrogen ở số không, và tìm điện tích của oxygen tạo ra cùng moment lưỡng cực như quy tắc thứ nhất.

*(d)* Vậy một moment lưỡng cực có thể thuộc về nhiều bộ điện tích. Vì sao với nước thì khác (@ex:chg-water-from-three)?
:::

::: exercise exr:chg-methods-paragraph {level=1 kind=context}
**Đọc đoạn văn về phương pháp.** Đoạn này do chúng tôi nghĩ ra: "Cấu trúc của methanol được tối ưu hoá bằng B3LYP/6-31G*. Các điện tích được tính với bộ hàm cơ sở aug-cc-pVTZ. Nguyên tử oxygen có điện tích −0,52, phù hợp tốt với thí nghiệm. Moment lưỡng cực là 1,71 D. HOMO là một cặp electron riêng trên oxygen, điều này cho thấy phân tử phản ứng ở đó."

*(a)* Bên cạnh điện tích còn thiếu gì?

*(b)* Một trong các con số có thể phù hợp với một thí nghiệm. Đó là con số nào, và các tác giả nên in gì bên cạnh nó?

*(c)* Bộ aug-cc-pVTZ tốt cho một trong hai con số, và nguy hiểm cho con số kia, nếu quy tắc là quy tắc chia đôi. Hãy nói vì sao.

*(d)* Hãy viết lại câu cuối cùng, sao cho nó đúng.
:::

::: exercise exr:chg-three-lines {level=1 kind=data}
Ba quy tắc X, Y và Z *do chúng tôi nghĩ ra* được thử trên một nguyên tử oxygen với bốn bộ hàm lớn dần từ trái sang phải:

| Quy tắc | bộ 1 | bộ 2 | bộ 3 | bộ 4 |
| --- | ---: | ---: | ---: | ---: |
| X | −0,31 | −0,33 | −0,34 | −0,34 |
| Y | −0,55 | −0,68 | −0,71 | −0,72 |
| Z | −0,36 | −0,74 | −0,49 | −0,11 |

*(a)* Quy tắc nào đếm hàm và chia đôi? Điều gì cho bạn biết?

*(b)* Cả X và Y đều đứng yên ở cuối. Có phải một trong hai nhất định sai không?

*(c)* Cô bạn của bạn có −0,71 theo quy tắc Y với bộ 3 cho một phân tử, và −0,34 theo quy tắc X với bộ 4 cho một phân tử khác. Cô ấy nói rằng nguyên tử oxygen thứ nhất âm gấp đôi. Cô ấy có thể nói được gì?

*(d)* Bộ 4 lớn nhất, và nó có năng lượng thấp nhất. Trong ba con số ở cột của nó, bạn sẽ in con số nào vào một bảng, và kèm những lời nào?
:::

::: exercise exr:chg-guess-the-dipole {level=1 kind=estimation}
**Hãy đoán sai số trước.** Moment lưỡng cực đo được của nước là 1,86 D. Moment của đám mây của chúng ta trong STO-3G cách nó bao xa, và trong 6-31G* thì bao xa? Hãy viết ra hai con số bạn đoán bằng D, kèm dấu của chúng. Rồi hãy xem @ex:chg-measured-dipoles.

*(a)* Bạn đã đoán quá lớn hay quá nhỏ?

*(b)* Hãy đổi một sai số 0,20 D sang $e$ pm. Bao nhiêu electron phải chuyển từ các nguyên tử hydrogen sang oxygen, qua 59,7 pm dọc theo đường giữa, để tạo ra nó?

*(c)* Nước có 10 electron. Đó là phần nào trong số ấy?

*(d)* Năm điện tích của @fig:chg-opening khác nhau bao nhiêu? Hãy so với (b).
:::

::: exercise exr:chg-sum-is-the-charge {level=2 kind=derivation}
Một phân tử có các hạt nhân $Z_\mathrm A$ và $N$ electron.

*(a)* Lấy tích phân của mật độ $\rho = \sum_{\mu\nu}P_{\mu\nu}\phi_\mu\phi_\nu$ trên toàn không gian. Viết kết quả bằng các ma trận $\mathsf P$ và $\mathsf S$.

*(b)* Hãy chứng tỏ rằng các điện tích của @eq:chg-mulliken cộng lại bằng điện tích của phân tử.

*(c)* Điều này đúng với mọi cách chia phần xen phủ, hay chỉ với cách chia đôi?

*(d)* Một tổng đúng có cho thấy từng điện tích là tốt không?
:::

::: exercise exr:chg-two-scales {level=2 kind=data views=true}
@fig:chg-problem-scales có hai phân tử lấy từ một buổi nói chuyện. Cả hai đều *do chúng tôi nghĩ ra*, và mỗi phân tử có hai nguyên tử. Người nói đã bảo: "Phân tử bên trái có phía âm mạnh hơn nhiều."

*(a)* Hãy đọc hai thang màu. Theo các màu, điện thế thấp nhất ở rìa của mỗi phân tử là bao nhiêu?

*(b)* Người nói có đúng không?

*(c)* Bạn sẽ hỏi gì trước khi đem chúng ra so với nhau? Hãy nêu hai điều mà hình không cho biết.

*(d)* *Cốc, quả cầu, đám mây.* Với mỗi thứ, hãy nói bằng một câu xem sự khác nhau có nghĩa gì cho một chất lỏng gồm các phân tử này, cho một hàng xóm đơn lẻ, và cho đám mây.
:::

::: figure fig:chg-problem-scales {fig=q2-11-problem-red-place width=1}
Hai phân tử do chúng tôi nghĩ ra, lấy từ một buổi nói chuyện, mỗi phân tử có một thang riêng, tính bằng kJ/mol cho một điện tích $+1\,e$. Các quả cầu trắng là các nguyên tử.
:::

::: exercise exr:chg-ion-needs-a-zero {level=2 kind=derivation}
Một phân tử có điện tích tổng cộng $Q$ và moment lưỡng cực $\boldsymbol\mu$. Bạn dời gốc toạ độ đi $\mathbf d$.

*(a)* Đưa các chỗ mới vào @eq:chg-dipole. Hãy chứng tỏ rằng moment lưỡng cực mới là $\boldsymbol\mu - Q\,\mathbf d$.

*(b)* Từ đó suy ra điều gì cho một phân tử trung hoà?

*(c)* Gốc toạ độ của một ion có $Q = +1\,e$ dời đi 100 pm. Moment lưỡng cực thay đổi bao nhiêu?

*(d)* Hai chương trình in ra 1,2 D và 3,6 D cho cùng một ion với cùng một đám mây. Bạn hỏi gì?
:::

::: exercise exr:chg-propane {level=2 kind=data}
Sáu quy tắc cắt đám mây của propane, C₃H₈. Các con số do người khác tính [@vegamartin2026].

| Nguyên tử | Löwdin | Löwdin có trọng số | Mulliken | MD | DPOD | trường |
| ------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| C ở giữa | −0,90 | −0,34 | −0,31 | 0,09 | 0,00 | 0,20 |
| mỗi C ở đầu | −0,76 | −0,55 | −0,89 | 0,11 | 0,10 | −0,40 |
| mỗi H của CH₂ | 0,32 | 0,18 | 0,25 | −0,03 | −0,02 | 0,00 |
| một H của mỗi CH₃ | 0,29 | 0,18 | 0,27 | −0,03 | −0,01 | 0,09 |
| mỗi H còn lại của CH₃ | 0,30 | 0,18 | 0,26 | −0,05 | −0,03 | 0,10 |

MD và DPOD là hai quy tắc được dựng bằng các moment lưỡng cực. Bài báo giải thích chúng.

*(a)* Nguyên tử nào nhận được những câu trả lời khác nhau nhất?

*(b)* Những quy tắc nào nói rằng nguyên tử carbon ở giữa mang điện dương? Bạn có nói như vậy với một đồng nghiệp không?

*(c)* Moment lưỡng cực đo được là 0,084 D [@cccbdbdipoles2022]. Vì sao nó nhỏ như vậy, dù các điện tích là bao nhiêu?

*(d)* Với mỗi quy tắc, hãy cộng các điện tích của nhóm CH₂ và của một nhóm CH₃. Bây giờ các quy tắc có gần nhau hơn không? Vì sao?
:::

::: exercise exr:chg-story-with-charges {level=2 kind=context}
Đoạn này do chúng tôi nghĩ ra: "Nguyên tử carbon của formaldehyde có điện tích +0,25 và của acetone có +0,43. Formaldehyde nhận nước dễ hơn nhiều. Chúng tôi tính điện tích thứ nhất với một bộ nhỏ và điện tích thứ hai với một bộ lớn, cả hai theo lối chia đôi. Nguyên tử carbon dương hơn của acetone bị hai nhóm methyl vây quanh, điều này giải thích kết quả."

*(a)* Nếu chỉ dựa vào các điện tích, bạn sẽ dự đoán khác. Dự đoán gì?

*(b)* Hãy tìm ba lỗi trong lập luận.

*(c)* Bạn sẽ tính con số nào để thử xem một phân tử nhận nước dễ đến đâu? (Tập O2, Chương 2 đo nó.)

*(d)* Hãy viết hai câu về formaldehyde và acetone mà vẫn đúng.
:::

::: exercise exr:chg-judge-of-a-set {level=2 kind=data}
Bốn lần chạy cho nước với B3LYP, do người khác tính [@cccbdbcharges2022]. Điện tích theo lối chia đôi.

| Bộ hàm | moment lưỡng cực, D | điện tích của oxygen |
| ------------ | ---: | ---: |
| cc-pVTZ | 1,919 | −0,436 |
| aug-cc-pVTZ | 1,847 | −0,355 |
| aug-cc-pVQZ | 1,846 | −0,588 |
| Sadlej pVTZ | 1,862 | +0,623 |

*(a)* Moment lưỡng cực đo được là 1,857 D. Hãy xếp bốn bộ theo thứ tự, bộ tốt nhất đứng đầu.

*(b)* Hãy đặt các *điện tích* lên các hạt nhân. Oxygen cách điểm giữa của hai nguyên tử hydrogen 59 pm. Mỗi hàng tạo ra moment lưỡng cực nào, và nó chỉ về phía nào?

*(c)* Một đồng nghiệp lấy aug-cc-pVQZ cho trường lực của cô ấy, vì điện tích của nó tạo ra moment lưỡng cực tốt nhất ở (b). Bạn nói gì?

*(d)* Oxygen cần điện tích nào để tạo ra 1,857 D? Bạn sẽ thử quy tắc nào của chương này trước, để đến gần nó?
:::

::: exercise exr:chg-turn-and-keep {level=3 kind=derivation}
Hai orbital đã đầy $\varphi_1$ và $\varphi_2$ có độ dài 1 và vuông góc với nhau. Hãy xoay chúng theo @eq:chg-turn.

*(a)* Hãy chứng tỏ rằng $\varphi_1'^2 + \varphi_2'^2 = \varphi_1^2 + \varphi_2^2$ ở mỗi chỗ.

*(b)* Hãy chứng tỏ rằng hai orbital mới cũng có độ dài 1 và vuông góc với nhau.

*(c)* Các mức là $\varepsilon_1$ và $\varepsilon_2$, và giữa $\varphi_1$ và $\varphi_2$ không có sự ghép. Hãy tìm năng lượng trung bình của $\varphi_1'$ và sự ghép giữa $\varphi_1'$ và $\varphi_2'$.

*(d)* Hãy đưa vào −12,6 và −14,8 eV và 45°. Từ kết quả của bạn, làm sao lấy lại được hai mức cũ?

*(e)* Vì sao chứng minh ấy không còn đúng nếu một trong hai orbital còn trống?
:::

::: exercise exr:chg-blind-fit {level=3 kind=derivation}
Methane có carbon ở giữa và bốn nguyên tử hydrogen ở cách 109 pm. Hãy đặt $+1\,e$ lên carbon và $-\tfrac14\,e$ lên mỗi nguyên tử hydrogen.

*(a)* Moment lưỡng cực lớn bao nhiêu?

*(b)* Hãy tính điện thế ở khoảng cách 300 pm từ carbon, theo hướng của một trong các nguyên tử hydrogen. Khi ấy ba nguyên tử kia ở cách 351,7 pm. Hai điện tích, mỗi điện tích một $e$, có $1389{,}4/r$ kJ/mol, với $r$ tính theo đơn vị 100 pm.

*(c)* Cũng như vậy ở giữa các nguyên tử hydrogen: ở một chỗ cách 300 pm, hai trong số chúng ở cách 253,2 pm và hai ở cách 373,8 pm.

*(d)* Một mình $+1\,e$ cho bao nhiêu ở khoảng cách này? Hãy so sánh.

*(e)* Một phép khớp không thấy được điện thế dưới 1 kJ/mol. Khi ấy điện tích của carbon không chắc chắn đến mức nào?
:::

::: exercise exr:chg-a-rule-of-your-own {level=3 kind=context}
Hãy nghĩ ra một quy tắc trao cho mỗi nguyên tử một điện tích.

*(a)* Viết nó trong nhiều nhất ba câu, sao cho một người khác nhận được cùng những con số.

*(b)* Nó trả lời câu hỏi nào?

*(c)* Hãy thử nó trên giấy: tổng có cho điện tích của phân tử không? Hai nguyên tử giống nhau do đối xứng có nhận cùng một điện tích không? Điều gì xảy ra với hydrogen nếu mọi hàm ngồi trên hàng xóm của nó?

*(d)* Quy tắc của bạn có giới hạn khi bộ hàm lớn lên không? Làm sao bạn biết?

*(e)* Hãy đưa ba câu của bạn cho một người khác, và để cô ấy áp dụng chúng cho @ex:chg-two-functions. Hai bạn có được cùng một con số không?
:::
