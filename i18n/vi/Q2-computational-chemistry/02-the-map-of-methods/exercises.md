---
title: Bài tập
source: content/Q2-computational-chemistry/02-the-map-of-methods/exercises.md
source_hash: "1b747787"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Dùng 1 $E_\mathrm{h}$ = 2625,5 kJ/mol. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:lev-read-five-names {level=1 kind=context}
Đọc to từng cái tên. Hãy nói năng lượng đến từ phương pháp nào, trong bộ hàm nào, và cấu trúc lấy từ đâu.

- *(a)* HF/cc-pVTZ
- *(b)* CCSD(T)/cc-pVTZ//MP2/cc-pVDZ
- *(c)* PBE-D4/def2-SVP
- *(d)* B3LYP-D4/def2-TZVP//GFN2-xTB
- *(e)* "Mọi phép tính được làm bằng ωB97X-V." Còn thiếu gì?
:::

::: exercise exr:lev-names-and-times {level=1 kind=estimation}
@fig:lev-jobs có một danh sách việc. Mỗi dòng cho thời gian của một lần chạy nhỏ, phương pháp, và phân tử mới lớn hơn mấy lần.

- *(a)* Đoán thứ tự của bốn thời gian trước khi tính.
- *(b)* Tính từng thời gian bằng @eq:lev-scaling.
- *(c)* Nếu bạn đoán sai kích thước 1,5 lần thì việc nào gây rắc rối nhất?
:::

::: figure fig:lev-jobs {fig=q2-02-problem-names-and-times width=0.95}
Dành cho @exr:lev-names-and-times. Bốn việc.
:::

::: exercise exr:lev-thirty-functions {level=1 kind=computation}
Một phân tử nhỏ có 30 hàm.

- *(a)* Có bao nhiêu tích $ab$ khác nhau?
- *(b)* Có bao nhiêu tích phân $(ab\vert cd)$ khác nhau?
- *(c)* Chúng chiếm bao nhiêu bộ nhớ, nếu mỗi tích phân là tám byte?
- *(d)* So (b) với $K^4/8$. Công thức ngắn này thấp hơn bao nhiêu phần trăm?
:::

::: exercise exr:lev-who-sees-it {level=1 kind=context}
Với mỗi trường hợp, hãy nói phương pháp có lực hút giữa hai đám mây không chạm nhau hay không.

- *(a)* HF trong một bộ có 1000 hàm
- *(b)* PBE
- *(c)* PBE-D4
- *(d)* MP2
- *(e)* ωB97X-V
- *(f)* B3LYP trong bộ hàm lớn nhất mà bạn trả nổi
:::

## Một cây bút chì và một chút thời gian

::: exercise exr:lev-power-from-two {level=2 kind=derivation}
Bạn đo thời gian của một phương pháp cho hai phân tử có $K_1$ và $K_2$ hàm, và được $t_1$ và $t_2$.

- *(a)* Chỉ ra rằng $p = \ln(t_2/t_1)/\ln(K_2/K_1)$, nếu @eq:lev-scaling đúng.
- *(b)* Dùng nó cho B3LYP trong @fig:lev-chains: 57,2 s với butane có 106 hàm, và 166,3 s với octane có 202 hàm. $p$ là bao nhiêu?
- *(c)* $p$ của bạn cách xa 4. Hãy nêu hai lí do.
- *(d)* Mỗi thời gian có thể sai đến 10 phần trăm, một cái cao lên và một cái thấp xuống. $p$ có thể sai bao nhiêu?
:::

::: exercise exr:lev-guess-the-error {level=2 kind=data}
**Đoán sai số trước.** Phản ứng cháy của methane, $\ce{CH4 + 2 O2 -> CO2 + 2 H2O}$, có năng lượng quy chiếu −811,8 kJ/mol. Các hạt nhân được giữ đứng yên, nên đây không phải là nhiệt trong một cái bảng.

- *(a)* HF/STO-3G, PBE/cc-pVTZ và B3LYP/cc-pVTZ lệch bao nhiêu? Viết ra ba con số bạn đoán, tính bằng kJ/mol, trước khi đọc tiếp.
- *(b)* Các sai số là +798,7; +95,0 và +76,3 kJ/mol. Hãy tính mỗi sai số ra phần trăm của năng lượng.
- *(c)* Một kĩ sư cần năng lượng này đúng đến 1 phần trăm. Phương pháp nào trong ba phương pháp dùng được?
- *(d)* Một nhà hoá học dùng cùng phương pháp ấy cho khoảng chênh giữa hai hình dạng và nói: "Với phản ứng cháy, sai số chỉ có 9 phần trăm, vậy khoảng chênh 2,5 kJ/mol của tôi đúng đến 0,2 kJ/mol." Sai ở chỗ nào?
:::

::: exercise exr:lev-mean-and-worst {level=2 kind=data views=true}
Hai phương pháp có những sai số sau đây với sáu phản ứng, tính bằng kJ/mol. Các con số là do chúng tôi nghĩ ra. Phương pháp P: +4; +5; +3; +6; +4; +5. Phương pháp Q: −2; +1; 0; +2; −1; −18.

- *(a)* Bằng số: với cả hai, tính trung bình, độ lớn trung bình và trường hợp tệ nhất.
- *(b)* Bằng hình: vẽ mỗi phương pháp thành một hàng điểm trên cùng một trục số.
- *(c)* Mỗi phương pháp một câu: nó mắc loại sai số nào?
- *(d)* Bạn chọn phương pháp nào cho phản ứng thứ bảy? Phương pháp nào có thể sửa cho tốt hơn chỉ bằng một phép trừ?
:::

::: exercise exr:lev-two-paragraphs {level=2 kind=context}
@fig:lev-paragraph có một đoạn văn tả một phép tính, viết bằng lời của chúng tôi.

- *(a)* Viết tên đầy đủ của mức lí thuyết dùng cho các năng lượng.
- *(b)* Một câu vi phạm @law:lev-same-for-both. Câu nào?
- *(c)* Muốn làm lại phép tính, bạn cần những thông tin nào, và ở đây thiếu phần nào?
:::

::: figure fig:lev-paragraph {fig=q2-02-problem-methods-paragraph width=1}
Dành cho @exr:lev-two-paragraphs. Một đoạn văn do chúng tôi nghĩ ra, có một lỗi.
:::

::: exercise exr:lev-pairs-of-butane {level=2 kind=estimation}
Một định thức bỏ sót từ 1 đến 2 eV cho mỗi cặp electron (@sec:mis-count-pairs). Một electronvolt là 96,5 kJ/mol.

- *(a)* Butane, $\ce{C4H10}$, có bao nhiêu electron, và bao nhiêu cặp?
- *(b)* Với phân tử này, HF bỏ sót khoảng bao nhiêu năng lượng, tính bằng kJ/mol?
- *(c)* Một nhà hoá học cần khoảng chênh giữa hai hình dạng của butane, khoảng 2,5 kJ/mol. Đó là phần nào của (b)?
- *(d)* Vậy mà HF không sai khoảng chênh ấy hàng nghìn kJ/mol. Vì sao?
:::

::: exercise exr:lev-exists-but-unknown {level=2 kind=context}
"Phiếm hàm chính xác có tồn tại, và không ai biết nó."

- *(a)* Hãy cho một ví dụ, từ đời sống hằng ngày hoặc từ toán học, về một thứ phải tồn tại dù không ai chỉ ra được nó.
- *(b)* Một người bạn nói: "Thế thì một chứng minh như vậy vô dụng." Hãy nêu một lí do để cãi lại.
- *(c)* Làm sao bạn biết được một phiếm hàm mới có tốt không, nếu không so được nó với phiếm hàm chính xác?
:::

## Cho một buổi tối dài

::: exercise exr:lev-three-gates {level=3 kind=estimation}
Một nghiên cứu có 200 phân tử. Cổng 1 tính 50 hình dạng của mỗi phân tử bằng GFN2-xTB, mỗi hình dạng 2 s. Cổng 2 lấy 3 hình dạng tốt nhất của mỗi phân tử và tìm cấu trúc của chúng bằng một phiếm hàm, mỗi cấu trúc 20 min. Cổng 3 nhận 10 phân tử và cần 2 năng lượng CCSD(T) cho mỗi phân tử, mỗi năng lượng 5 giờ.

- *(a)* Mỗi cổng mất bao lâu, và cả nghiên cứu mất bao lâu?
- *(b)* Bạn có bốn bộ xử lí, và mỗi lần chạy dùng một. Bạn phải chờ bao lâu?
- *(c)* Nghiên cứu tiếp theo có các phân tử lớn gấp 1,5 lần. Lấy các luỹ thừa 3, 4 và 7. Bây giờ cổng nào đắt nhất?
- *(d)* Bạn phải tiết kiệm một nửa thời gian của (c). Bạn tiết kiệm ở đâu, và bạn liều điều gì?
:::

::: exercise exr:lev-rounds-that-swing {level=3 kind=derivation}
Gần cuối, một vòng biến phần dư $r$ thành $-q\,r$ với một số dương $q$. Bây giờ bạn không lấy hẳn đám mây mới, mà trộn một phần $m$ của nó với $1 - m$ của đám mây cũ.

- *(a)* Nếu không trộn thì điều gì xảy ra với $q$ = 0,5, với $q$ = 1 và với $q$ = 1,2?
- *(b)* Chỉ ra rằng khi trộn, mỗi vòng nhân phần dư với $1 - m(1 + q)$.
- *(c)* Với $q$ = 1,2 thì $m$ nào làm các vòng đứng yên lại? $m$ nào là tốt nhất?
- *(d)* Trong một phân tử thật có nhiều $q$ như thế, mỗi cách đám mây có thể xê dịch cho một $q$. Hai trong số đó là 0,2 và 1,2. $m$ nào làm cho thừa số lớn hơn trong hai thừa số nhỏ nhất có thể?
:::

::: exercise exr:lev-error-that-grows {level=3 kind=data}
Một phương pháp cho năng lượng tách một alkane ra thành các nguyên tử quá nhỏ: nhỏ hơn 6, 11, 16 và 21 kJ/mol với một, hai, ba và bốn nguyên tử carbon. Các con số là do chúng tôi nghĩ ra.

- *(a)* Viết sai số thành một công thức theo số nguyên tử carbon $n$.
- *(b)* Bạn chờ đợi gì với $n$ = 20? Bản thân năng lượng là 1759 kJ/mol với methane, và mỗi nguyên tử carbon tiếp theo cùng hydrogen của nó thêm khoảng 1220 kJ/mol. Tính ra phần trăm thì sai số lớn hơn hay nhỏ hơn so với methane?
- *(c)* Sai số của phản ứng $\ce{C3H8 + CH4 -> 2 C2H6}$ là bao nhiêu?
- *(d)* Còn của $\ce{C4H10 + 3 H2 -> 4 CH4}$, nếu phương pháp chính xác với $\ce{H2}$?
- *(e)* Từ (c) và (d), bạn thấy quy tắc nào cho những phản ứng tốt?
:::

::: exercise exr:lev-stretched-bond {level=3 kind=context views=true}
Có người muốn cả đường cong của ethane khi hai nửa của nó bị kéo xa nhau, đến năm lần độ dài liên kết.

- *(a)* Bằng hình: phác đường cong mà bạn nghĩ HF sẽ cho, và đường cong thật. Hai đường bắt đầu tách nhau ở đâu?
- *(b)* Bằng lời, cho một người bạn chưa học hoá học lượng tử: vì sao một định thức thất bại ở chỗ rất xa?
- *(c)* Bằng số: dùng @fig:lev-gap. Với $\ce{H2}$ ở 529 pm, điểm cuối cùng, HF sai bao nhiêu?
- *(d)* CCSD(T) cũng bắt đầu bằng một định thức. Bạn có tin nó ở năm lần độ dài không? Bạn nói gì với người ấy?
:::

::: exercise exr:lev-six-constants {level=3 kind=data}
Một phương pháp mới có sáu hằng số. Các tác giả khớp chúng theo 100 năng lượng. Độ lớn trung bình của sai số là 5 kJ/mol với 100 năng lượng ấy. Với 30 năng lượng khác cùng loại, nó là 6 kJ/mol. Với 30 cặp phân tử chạm vào nhau, nó là 22 kJ/mol. Mọi con số đều do chúng tôi nghĩ ra.

- *(a)* Con số nào trong ba con số nên đứng trên hộp? Vì sao không phải con số đầu tiên?
- *(b)* Chênh lệch nhỏ giữa 5 và 6 nói với bạn điều gì? Còn chênh lệch lớn đến 22?
- *(c)* Một phương pháp khác có 60 hằng số, khớp theo cùng 100 năng lượng ấy, và đạt 2 kJ/mol. Bạn hỏi gì trước khi mua nó?
- *(d)* Hai trong sáu hằng số lúc nào cũng thay đổi cùng nhau khi người ta khớp lại với những năng lượng khác. Điều đó nói gì về chúng?
:::
