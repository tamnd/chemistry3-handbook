---
title: Một phép thử và các con số của nó
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/02-a-test-and-its-numbers.md
source_hash: 504fd8ef
translator: agent:vi-2026-12
reviewed_by: ""
---
Một sợi dây và một quả cân cho một con số. Muốn biết một kim loại, bạn phải kéo nó từ niutơn đầu tiên đến niutơn cuối cùng. Hãy theo một thanh của lớp học trên đường đi của nó.

## Một thanh trong máy {#sec:tou-one-bar-in-the-machine}

Thanh này dẹt, rộng 13,5 mm và dày 3,2 mm. Nó làm bằng một loại thép tên là 4130. Trên thanh có hai vạch dấu cách nhau 50 mm. Hai đầu thanh nằm trong hai ngàm kẹp khoẻ, và một đầu đo nhỏ kẹp vào giữa thanh để đọc xem khoảng cách ở đó tăng ra sao. Rồi ngàm trên bắt đầu đi, chậm và đều. Một máy tính ghi lực và khoảng cách, hết lần này đến lần khác.

Sau hai phút rưỡi, thanh đứt đôi. Lực lớn nhất là 21 000 N, xấp xỉ trọng lượng của một chiếc xe hơi hai tấn. Hãy chia mỗi lực cho diện tích, 43,2 mm², và mỗi độ dãn cho 50 mm. Bây giờ bạn thấy *thép* đã làm gì, chứ không chỉ riêng thanh này.

::: figure fig:tou-real-curve-of-steel {fig=m3-04-real-curve-of-steel width=1}
Đường cong ứng suất theo biến dạng của thanh thép 4130 thứ hai. Đoạn thẳng của @law:tou-hooke dốc đến mức trông như một bức tường. Bên phải vẽ lại đoạn ấy, rộng gấp bốn mươi lần. Số liệu lấy từ [@schuster2026].
:::

Sau mục vừa rồi, phần lớn @fig:tou-real-curve-of-steel là một bất ngờ. Đường thẳng, tức là toàn bộ định luật Hooke, đã hết trước khi biến dạng đạt 0,2 phần trăm. Mọi thứ ở bên phải nó là một kim loại đang nhượng bộ mà vẫn giữ. Với một lò xo thì đó là hết đời. Với một cánh cửa xe hơi thì đó là khởi đầu, vì tấm phẳng trở thành cánh cửa chính bằng cách ấy.

::: figure fig:tou-build-the-curve {fig=m3-04-build-the-curve width=1 interactive=tou-build-the-curve}
Một thanh ở năm thời điểm, và năm điểm trên đường cong của nó. Trên màn hình, bạn đi được qua phép thử từng bước một.
:::

Hãy lấy ngón tay đi dọc theo @fig:tou-build-the-curve. Từ a đến b, nhìn thanh chẳng thấy gì, vậy mà ứng suất đã lên tới bốn phần năm giá trị lớn nhất của nó. Từ b đến c, *cả thanh* dài ra, và chỗ nào cũng mảnh đi cùng một tỉ phần. Đến c thì có chuyện mới. Một chỗ trở nên mảnh hơn phần còn lại. Nó được gọi là *chỗ thắt*, và từ đây chỉ có chỗ thắt dãn ra. Đến e thì nó đứt.

## Chỗ cái lò xo kết thúc {#sec:tou-where-the-spring-ends}

Bạn được phép đặt lên thép này ứng suất đến mức nào, nếu muốn nó trở về như cũ? Bạn cần một con số, mà đường cong không dễ dàng đưa ra. Chỗ gãy khúc thì tròn. Người này đọc 320 MPa, người kia đọc 350.

Người ta đã thống nhất một quy tắc. Giả sử bạn bỏ tải ở đâu đó trên đoạn tròn. Thanh đi về theo một đường song song với đường đầu tiên, vì các lò xo giữa những nguyên tử vẫn như cũ. Nó không về đến 0. Một chút biến dạng còn lại mãi mãi. Quy tắc chọn điểm mà phần còn lại ấy là hai phần nghìn.

::: definition def:tou-yield (Giới hạn chảy) {lean="none: một quy tắc để đọc đường cong đo được"}
**Giới hạn chảy** $\sigma_\mathrm{y}$ là ứng suất mà sau đó, khi bỏ tải, còn lại biến dạng 0,2 phần trăm. Trên đường cong, hãy vẽ một đường song song với đoạn thẳng, dời sang phải 0,2 phần trăm. Đọc ứng suất ở chỗ nó gặp đường cong.
:::

::: figure fig:tou-offset {fig=m3-04-offset-of-two-in-a-thousand width=1}
Quy tắc đang làm việc. Giới hạn chảy của thanh này là 364 MPa. Lớp học tìm được 363 MPa bằng một chương trình của riêng họ.
:::

Vì sao là 0,2 phần trăm mà không phải 0,1? Trong tự nhiên không có lí do nào cả. Nó đủ lớn để thấy được, và đủ nhỏ để không gây hại trong phần lớn máy móc. Điều quan trọng là ai cũng dùng cùng một số.

## Đỉnh của ngọn đồi {#sec:tou-the-top}

::: definition def:tou-tensile-strength (Độ bền kéo) {lean="none: một quy tắc để đọc đường cong đo được"}
**Độ bền kéo** $\sigma_\mathrm{m}$ là ứng suất lớn nhất của phép thử, tức là lực lớn nhất chia cho tiết diện lúc đầu.
:::

Với thanh của ta, đó là 486 MPa. Sau đỉnh, đường cong đi xuống, dù máy vẫn kéo thanh dài thêm. Thép yếu đi chăng?

Không phải. Hãy nhìn cách ta tính ứng suất: ta cứ chia cho 43,2 mm², diện tích trước phép thử. Nhưng chỗ thắt mảnh hơn. Sau phép thử, lớp học đo ở đó được 29,7 mm². Lực cuối cùng là 15 600 N, vậy ở khoảnh khắc cuối, thép trong chỗ thắt chịu $15\,600/29{,}7 = \qty{525}{MPa}$. Con số ấy *lớn hơn* ở đỉnh. Kim loại bền lên cho đến phút chót, còn cái thanh yếu đi vì nó còn lại càng lúc càng ít.

Đó cũng là lí do có chỗ thắt. Chừng nào kim loại bền lên nhanh hơn thanh mất diện tích, thì chỗ yếu nào cũng tự lành: nó dãn một chút, bền hơn, rồi nhường việc dãn cho hàng xóm. Ở đỉnh, hai bên bằng nhau. Qua đỉnh, chỗ mảnh nhất mất nhiều hơn được, và toàn bộ phần dãn còn lại dồn cho nó.

Phép thử còn thêm một con số nữa. Hãy ghép hai nửa lại rồi đo khoảng cách giữa hai vạch dấu. Lúc đầu là 50 mm, bây giờ là 66,0 mm. *Độ dãn dài* là 32 phần trăm. Nó cho biết một kim loại chịu để cho kéo dài đến đâu trước khi đứt. Hãy cẩn thận với nó, vì chỗ thắt cũng được tính vào. Trên một đoạn dài hơn, vẫn chỗ thắt ấy chỉ là một phần nhỏ hơn (@exr:tou-neck-and-length).

## Mười một thanh cạnh nhau {#sec:tou-eleven-bars}

Bây giờ hãy làm như thế với cả mười một thanh. Với một cây bút chì thì hết trọn một buổi tối, và @lab:tou-eleven-bars chỉ cho bạn cách làm. Đây là kết quả.

::: figure fig:tou-eleven-strengths {fig=m3-04-eleven-strengths width=1}
Giới hạn chảy là ô vuông rỗng, độ bền kéo là chấm tròn. Đoạn nối giữa chúng càng dài thì kim loại càng cứng lên nhiều trên đường đi. Số liệu lấy từ [@schuster2026].
:::

Câu hỏi thứ nhất ở đầu chương đã có lời đáp. Thanh bền nhất là thanh thép 4130 thứ hai. Và số của các thanh sinh đôi nằm gần nhau: 405 và 394 MPa với thép 1018, 311 và 261 MPa với nhôm. Ba thanh đồng thau có trung bình 361 MPa và tản mát quanh đó 7 phần trăm.

Hãy nhìn thép 1018 và đồng. Ô vuông của chúng gần chạm vào chấm. Những thanh này đã dùng gần hết phần cứng lên của mình từ trước phép thử. Có lẽ chúng đã được cán nguội trong nhà máy. Các tờ ghi chép không nói vậy, nên ta ghi lại điều này như một phỏng đoán.

## Con số không chịu đứng yên {#sec:tou-modulus-wanders}

Câu hỏi thứ hai là thanh nào cứng vững nhất. Bạn biết phải làm gì. Môđun là độ dốc ở đoạn đầu (@def:tou-young-modulus). Vậy hãy lấy các số đọc của đoạn thẳng rồi vẽ một đường qua chúng. *Những số đọc nào thuộc về đoạn thẳng?*

::: figure fig:tou-wandering-modulus {fig=m3-04-one-modulus-that-wanders width=1}
Độ dốc ở đoạn đầu của mười một đường cong, mỗi đường đọc ba lần, trên ba khoảng khác nhau. Các vạch đỏ là những giá trị mà người khác đã đo cẩn thận [@wikipediayoungsmodulus2026].
:::

@fig:tou-wandering-modulus là một bức hình làm ta khó chịu. Thanh thép 4130 thứ nhất cho 199, 247 hoặc 327 GPa. Tất cả tuỳ vào việc bạn tin đoạn nào của đường cong. Thanh sinh đôi cho từ 138 đến 164 GPa. Loại thép nào cũng có môđun gần 200 GPa, vậy nếu một trong hai thanh này có đúng thì cũng chỉ là nhờ may. Chỉ có nhôm là ngoan.

Ở đây không ai làm ẩu. Cái khó nằm ở độ lớn của thứ phải đo. Hãy tính thử. Ở 200 MPa, một thanh thép có biến dạng $200/200\,000 = 0{,}001$. Trên 50 mm thì đó là 50 µm, nhỏ hơn bề dày một sợi tóc. Đầu đo trên thanh thứ hai đọc 66 µm, đầu đo trên thanh thứ nhất đọc 44 µm. Sai 16 µm chẳng là gì với bàn tay, nhưng là tất cả với một môđun.

Một sai số như thế từ đâu mà ra?

::: figure fig:tou-why-wrong {fig=m3-04-why-the-modulus-is-wrong width=1}
Ba cách để mất đi hoặc nhặt thêm vài phần trăm milimét.
:::

*Các ngàm kẹp.* Trong các tệp có sẵn một lời cảnh báo. Ở 200 MPa, các *ngàm kẹp* đã dời 1,13 mm, hơn hai mươi lần độ dãn giữa hai vạch dấu. Đầu thanh lún dần vào răng của ngàm, và khung máy cũng là một cái lò xo. Ai lấy quãng đi của ngàm mà chia cho 50 mm thì được môđun khoảng 9 GPa cho thép. Mềm như gỗ. Vậy lớp học đã làm đúng khi kẹp một đầu đo lên thanh.

*Các lưỡi.* Đầu đo chạm vào thanh bằng hai cái lưỡi. Nếu một lưỡi trượt đi một phần trăm milimét, môđun sai mất một phần năm.

*Cái thanh.* Một thanh hơi cong thì trước hết phải thẳng ra. Mặt này dài ra sớm hơn mặt kia, mà đầu đo chỉ nằm ở một mặt.

Lần này là do cách nào? Các tờ ghi chép không nói, và chúng tôi không biết. Muốn có một môđun tốt, người ta cần đầu đo tinh hơn, đặt ở cả hai mặt của thanh, và kéo vài lần ở xa bên dưới giới hạn chảy. Hoặc người ta gõ vào thanh rồi lắng nghe: thanh cứng vững ngân cao hơn.

## Bạn tin được con số nào? {#sec:tou-which-number}

Hãy so hai loại con số. Độ bền cần một lực và một diện tích. Lực là hàng nghìn niutơn, nên sai 10 N không đáng kể. Môđun cần một độ dãn vài phần trăm milimét, nên sai vài phần *nghìn* đã là đáng kể. Cùng một lớp học với cùng một cái máy cho ra một con số đúng trong vòng vài phần trăm, và một con số khác sai đến một nửa.

::: remark rem:tou-number-and-material (Con số của một phép thử)
Một phép thử cho biết một thanh đã cho gì, vào một ngày, với một đầu đo và một quy tắc. Muốn từ đó nói điều gì về *vật liệu*, hãy tìm ba thứ: nhiều thanh, độ tản mát của chúng, và sai số của thứ nhỏ nhất được đo làm kết quả thay đổi ra sao.
:::

Ngay cả con số tốt cũng cần cẩn thận. Đầu đo trên các thanh thép 1018 dừng ở gần 3 phần trăm, trong khi hai vạch dấu xa nhau thêm 13 và 14 phần trăm. Chúng tôi nghĩ chỗ thắt đã hình thành ở ngoài đầu đo, nên đầu đo không thấy nó. Nếu chỉ có đường cong ấy, bạn sẽ bảo thép này giòn.

::: figure fig:tou-check-read-the-curve {fig=m3-04-check-read-the-curve width=1}
Cho câu tự kiểm tra 1. Hai thanh của lớp học, không ghi tên. Số liệu lấy từ [@schuster2026].
:::

::: check chk:tou-a-test-and-its-numbers
1. Từ @fig:tou-check-read-the-curve, hãy đọc độ bền kéo của a và của b, và biến dạng ở chỗ mỗi đường cong kết thúc. Thanh nào có đoạn từ đỉnh đến cuối dài hơn?
2. Có người tăng tải cho thanh ở @fig:tou-offset lên đến 364 MPa rồi bỏ tải. Biến dạng nào còn lại? Khi ấy đoạn giữa hai vạch dấu dài bao nhiêu?
3. Bạn của bạn có một tờ ghi *quãng đi của ngàm kẹp* và lực, không có đầu đo. Trong ba con số, môđun, giới hạn chảy và độ bền kéo, tin được con số nào nhất, và con số nào ít tin được nhất?
:::
