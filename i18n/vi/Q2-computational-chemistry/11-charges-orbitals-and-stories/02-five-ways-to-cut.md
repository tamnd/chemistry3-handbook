---
title: Năm cách cắt
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/02-five-ways-to-cut.md
source_hash: "a04ee477"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người ở chung một căn hộ, và có một hoá đơn tiền điện. Ai trả bao nhiêu? Họ có thể chia đôi. Họ có thể đếm số đèn trong mỗi phòng. Hoặc có người ngồi bên ngoài và nhìn các cửa sổ. Cả ba cách cộng lại đều đúng bằng hoá đơn. Một đám mây electron cũng có thể được chia theo đúng ba cách ấy: theo các hàm đã dựng nên nó, theo khoảng không gian, hoặc theo điều mà một người ngoài cảm thấy.

Chương này có năm quy tắc. Ba quy tắc đầu đếm các hàm, quy tắc thứ tư cắt không gian, và quy tắc thứ năm nhìn từ bên ngoài. Ở mỗi quy tắc, các electron của nguyên tử được đếm và trừ khỏi điện tích của hạt nhân. Phần còn lại là một **điện tích nguyên tử riêng phần**, ở đây gọi tắt là điện tích của nguyên tử. Các quy tắc chỉ khác nhau ở cách đếm.

## Một nửa của phần xen phủ {#sec:chg-halves}

Chương trình dựng đám mây của nó từ các hàm, và mỗi hàm ngồi ở một nguyên tử. Năm 1955, Robert Mulliken viết ra cách đếm với chúng [@mulliken1955]. Mật độ là một tổng trên các cặp hàm, $\sum P_{\mu\nu}\phi_\mu\phi_\nu$. Lấy tích phân của nó, bạn được số electron, $\sum P_{\mu\nu}S_{\mu\nu}$. Nếu cả hai hàm của một cặp ngồi ở một nguyên tử, các electron của cặp này thuộc về nguyên tử ấy. Nếu chúng ngồi ở hai nguyên tử, mỗi nguyên tử được một nửa.

::: figure fig:chg-halves {fig=q2-11-share-by-halves width=1}
Hai hàm trên hai nguyên tử. Mỗi bình phương thuộc về một nguyên tử. Tích ở giữa thuộc về cả hai, và quy tắc thứ nhất cắt nó làm đôi.
:::

Hãy cộng lại phần mà một nguyên tử nhận được, như ở @fig:chg-halves, và bạn có quy tắc lâu đời nhất còn được dùng.

::: definition def:chg-mulliken (Điện tích theo lối chia đôi) {concept=atomic-charge lean="none: một tổng các tích của những phần tử ma trận"}
*Điện tích Mulliken* của nguyên tử A là điện tích hạt nhân của nó trừ đi số electron mà cách chia này đưa cho các hàm của nó:
$$ q_\mathrm A = Z_\mathrm A - \sum_{\mu\,\text{ở A}}(\mathsf{PS})_{\mu\mu}. $$ {#eq:chg-mulliken}
:::

::: example ex:chg-two-functions (Một liên kết gồm hai hàm)
*Một liên kết có hai electron trong orbital $0{,}40\,\phi_1 + 0{,}75\,\phi_2$. Độ xen phủ là $S = 0{,}50$. Mỗi nguyên tử được bao nhiêu electron?*

*Chuẩn.* $0{,}40^2 + 0{,}75^2 + 2\cdot0{,}40\cdot0{,}75\cdot0{,}50 = 0{,}1600 + 0{,}5625 + 0{,}3000 = 1{,}0225$. Orbital có chuẩn hơi lớn quá. Đến cuối chúng ta chia cho nó.

*Ba phần,* mỗi phần cho hai electron: 0,320 trên nguyên tử 1, 1,125 trên nguyên tử 2, và 0,600 trong phần xen phủ.

*Chia đôi.* Nguyên tử 1 được $(0{,}320 + 0{,}300)/1{,}0225 = 0{,}61$, và nguyên tử 2 được $(1{,}125 + 0{,}300)/1{,}0225 = 1{,}39$. Tổng là 2,00.

*Các điện tích.* Nếu mỗi nguyên tử góp một electron, các điện tích là +0,39 và −0,39.
:::

Vì sao lại chia đôi? Hãy nhìn các hệ số. Nguyên tử 2 có phần trong orbital gần gấp đôi nguyên tử 1, vậy mà nó vẫn chỉ được một nửa của phần xen phủ. Không có gì trong tự nhiên nói rằng điều này đúng hay sai. Đó là một quy tắc.

Quy tắc này có một chỗ yếu. Nó hỏi *tâm* của một hàm nằm ở đâu, chứ không hỏi hàm ấy lớn ở đâu. Một bộ có các hàm rộng thì có vài hàm ở carbon vươn xa sang tận nguyên tử oxygen. Nếu chương trình dùng một hàm như thế để mô tả đám mây *ở chỗ oxygen*, các electron lại được ghi vào sổ của carbon.

Hãy đẩy điều này đến cùng. Lấy nước, và đặt *tất cả* các hàm lên nguyên tử oxygen, một số lượng lớn. Đủ nhiều hàm thì bạn mô tả được bất cứ đám mây nào từ một tâm. Năng lượng ổn, mật độ ổn, moment lưỡng cực ổn. Và quy tắc cho mỗi nguyên tử hydrogen điện tích +1, vì trên nó không có hàm nào để giữ một electron.

## Trước hết hãy làm cho chúng vuông góc {#sec:chg-square-first}

Phần xen phủ gây ra rắc rối, vậy ta có thể bỏ nó đi trước khi đếm. Tập Q1 đã làm điều này để giải phương trình của các orbital (@sec:gue-make-square). Có một cách đối xử với mọi hàm như nhau và thay đổi chúng ít nhất có thể. Per-Olov Löwdin mô tả nó năm 1950 [@lowdin1950], và các điện tích đếm được sau đó mang tên ông.

Với hai hàm của @ex:chg-two-functions, các hệ số mới là 0,580 và 0,828. Bình phương của chúng, nhân hai và chia cho chuẩn, là 0,66 và 1,34 electron. Các điện tích là +0,34 và −0,34. *Vẫn hai electron ấy, vẫn đám mây ấy, mà 0,05 electron đã đổi chủ,* vì chúng ta đếm theo cách khác.

Như vậy có tốt hơn không? Không còn điện tích nào sinh ra từ một phần xen phủ nữa, và điều đó loại đi một số kết quả kì quặc nhất. Nhưng các hàm mới là những hỗn hợp. Bây giờ có một chút carbon trong các hàm "của oxygen", và các hàm rộng bị trộn nhiều hơn các hàm khác.

## Một bộ nhỏ của nguyên tử {#sec:chg-intrinsic}

Cả hai quy tắc đều khổ vì một bộ tốt có nhiều hàm. Vậy sao không đếm với ít hàm thôi? Một nguyên tử oxygen tự do có năm orbital chứa electron: 1s, 2s và ba orbital 2p. Năm 2013, Gerald Knizia chỉ ra cách lấy vài hàm ấy và uốn chúng cho đến khi chúng mô tả *đúng hẳn* các orbital đã đầy của phân tử [@knizia2013]. Bộ lớn làm phần việc nặng, còn việc đếm thì chạy trên một nhúm hàm của các nguyên tử. Ông gọi chúng là các orbital nguyên tử nội tại. Chúng tôi in các điện tích này dưới tên "nội tại".

Quy tắc này cần câu trả lời cho một câu hỏi mà các quy tắc kia không có: nguyên tử tự do trông thế nào? Lựa chọn ấy nằm khuất trong một bảng bên trong chương trình.

## Cắt không gian {#sec:chg-hirshfeld}

Bây giờ hãy quên các hàm đi, và nhìn đám mây. Ở một chỗ nào đó gần liên kết, mật độ là 0,30 electron trên một đơn vị thể tích. Phần ấy thuộc về ai? Năm 1977, Fred Hirshfeld hỏi xem các nguyên tử *tự do* sẽ có gì ở chỗ đó [@hirshfeld1977]. Nếu nguyên tử carbon tự do có 0,05 ở chỗ này và nguyên tử oxygen tự do có 0,15, thì oxygen được ba phần tư của những gì có ở đó trong phân tử, và carbon được một phần tư. Đó là cách một công ti chia tiền cho các chủ của nó: theo phần vốn mà họ đã góp. Các bài báo về sau gọi những quy tắc kiểu này là quy tắc của các cổ đông [@manz2020].

Vậy ranh giới thì mềm. Gần một hạt nhân, hầu như mọi thứ thuộc về nó. Ở giữa thì cả hai đều có phần. Quy tắc không quan tâm những hàm nào đã làm nên đám mây. Đó là điều hay khi bạn đổi bộ hàm. Nhưng nó xuất phát từ các nguyên tử tự do trung hoà, nên các điện tích của nó ra nhỏ. Một nghiên cứu khác đã đếm khoảng 2000 phân tử với 26 quy tắc. Quy tắc này cho các điện tích nhỏ nhất trong tất cả, và các điện tích lớn nhất đến từ một quy tắc cắt qua những chỗ thấp của mật độ. Giữa hai bên là một hệ số gần bằng năm [@manz2020].

## Hỏi từ bên ngoài {#sec:chg-field}

Quy tắc cuối cùng hoàn toàn không nhìn vào các electron. Giả sử bạn muốn biết một hàng xóm cảm thấy gì. Hàng xóm thì ở bên ngoài, và ở đó phân tử tạo ra một điện thế. Vậy hãy lấy vài trăm điểm quanh phân tử, tính điện thế thật của các hạt nhân và đám mây ở mỗi điểm, rồi tìm những điện tích điểm đặt trên các nguyên tử tạo ra gần đúng điện thế ấy (@fig:chg-fit). U. Chandra Singh và Peter Kollman công bố một quy tắc như thế năm 1984 [@singhkollman1984].

::: figure fig:chg-fit {fig=q2-11-fit-from-outside width=1}
Các điểm quanh nước nơi điện thế được khớp. Chúng nằm trên bốn bức tường, từ 1,4 đến 2,0 lần kích thước của các nguyên tử. Hình vẽ bỏ đi các điểm ở phía trước.
:::

Quy tắc này trả lời một câu hỏi rõ ràng, và ta nói được câu trả lời tốt đến đâu: điện thế của các điện tích lệch điện thế thật bao nhiêu? Nhưng nó có một điểm mù. Một nguyên tử nằm sâu bên trong phân tử thì ở xa mọi điểm, và các hàng xóm của nó nằm chắn ở giữa. Bạn có thể thêm điện tích cho nó và lấy đúng ngần ấy từ các nguyên tử quanh nó, mà bên ngoài hầu như không có gì thay đổi. Phép khớp vẫn cho nó một con số, với bốn chữ số. Ở @exr:chg-blind-fit bạn tính xem nó mù đến đâu, với nguyên tử carbon của methane. Với nước thì phép khớp nhìn rõ: dời điện tích của oxygen đi 0,1 $e$, để các nguyên tử hydrogen dời theo, và độ lệch tăng từ 6,1 lên 9,8 kJ/mol (B3LYP/6-31G*).

Với nước, bạn không cần chương trình nào cho một phép khớp như vậy. Ba nguyên tử, hai trong số đó giống nhau, và tổng bằng không: còn một số tự do, và moment lưỡng cực ấn định nó.

::: example ex:chg-water-from-three (Nước từ moment lưỡng cực của nó)
*Những điện tích nào trên ba nguyên tử của nước tạo ra moment lưỡng cực của nó? Các liên kết OH dài 95,78 pm, và góc là 104,48°.*

*Khoảng cách.* Đường giữa hai liên kết chia góc làm đôi. Dọc theo đường ấy, các nguyên tử hydrogen cách nguyên tử oxygen $95{,}78\cdot\cos 52{,}24° = 58{,}65$ pm.

*Quy tắc của Tập P1.* Một điện tích nguyên tố đi qua 100 pm tạo ra 4,803 D (@def:sha-dipole). Với điện tích $q$ trên mỗi nguyên tử hydrogen, moment lưỡng cực là $2q\cdot0{,}5865\cdot4{,}803 = 5{,}634\,q$ tính bằng D.

*Một phân tử trong pha khí* có 1,855 D [@cccbdb2022]. Vậy $q = 0{,}329$, và oxygen có −0,66.

*Một mô hình cho chất lỏng* có 2,35 D (@fig:spr-water). Vậy $q = 0{,}417$, và oxygen có −0,83.

*Kiểm tra.* Mô hình TIP3P có −0,834 trên oxygen [@lammpstip3p2026]. Bạn vừa tìm lại điện tích của nó, bằng một cosin và một phép chia.
:::

Nhưng hãy cẩn thận. Con số này trả lời câu hỏi "ba *điểm* nào tạo ra moment lưỡng cực này?". Nước không gồm ba điểm. Đám mây quanh nguyên tử oxygen nghiêng về phía các cặp electron riêng, và điều này tạo ra một phần của moment lưỡng cực mà không cần điện tích nào trên nguyên tử nào cả.

## Quy tắc nào cho việc gì? {#sec:chg-which-rule}

@fig:chg-rules đặt năm quy tắc cạnh nhau. Không quy tắc nào sai. Mỗi quy tắc là câu trả lời chính xác cho một câu hỏi mà bạn có thể đã hỏi hoặc không hề hỏi.

::: figure fig:chg-rules {fig=q2-11-five-rules-table width=1}
Năm quy tắc, câu hỏi mà mỗi quy tắc trả lời, và chỗ yếu của nó.
:::

Vậy điều ít nhất mà một điện tích cần là cái tên của nó.

::: law law:chg-name-the-rule (Một điện tích có ba cái tên) {evidence=lab:chg-dipole-by-three lean="none: một quy tắc khi viết, không phải một mệnh đề của toán học"}
Điện tích của một nguyên tử được nêu kèm quy tắc, phương pháp và bộ hàm. Hai điện tích chỉ được đem so với nhau nếu cả ba thứ đều giống nhau.
:::

::: check chk:chg-which-rule
@fig:chg-check-rule có bốn người cần một điện tích. Bạn sẽ đưa quy tắc nào cho mỗi người, và vì sao?
:::

::: figure fig:chg-check-rule {fig=q2-11-check-which-rule width=1}
Bốn người và điều họ muốn làm với một điện tích.
:::
