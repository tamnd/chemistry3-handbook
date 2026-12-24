---
title: Một thư mục tự giải thích
source: content/F5-programming-and-data-for-chemists/13-one-command/01-a-folder-that-explains-itself.md
source_hash: 3f302c1f
translator: agent:vi-2026-12
reviewed_by: ""
---

"Bạn gửi cho tôi các con số của Hình 3 được không?" Một câu hỏi thân thiện, trong một bức thư thân thiện, hai năm sau khi hình được vẽ. Bạn mở thư mục cũ. Có `final`, và có `final2`. Có `final_new_really`. Có `plot (copy)`, và một cái bảng chẳng có tên gì, chỉ có ngày tháng. Bạn nhớ rằng một trong số đó bị sai. Bạn không nhớ là cái nào.

## Cái ngăn kéo {#sec:onc-drawer}

Không ai cố ý làm ra một thư mục như vậy. Nó cứ lớn dần. Thứ hai hình đã xong, thứ ba có người thấy một chỗ sai, và thứ tư thì trễ hạn. Mỗi cái tên đều rõ ràng vào ngày nó được đặt. "Mới" là một từ hay cho đúng một buổi tối.

::: figure fig:onc-drawer {fig=f5-13-folder-from-the-drawer width=1}
Cùng một công việc, hai lần. Ở bên trái, các cái tên kể rằng ai đó đã mệt vào lúc nào. Ở bên phải, cái tên nào cũng nói bên trong có gì. Thư mục này do chúng tôi bịa ra.
:::

Hãy nhìn phía bên phải của @fig:onc-drawer. Chẳng có gì tài tình ở đó. Có ba chỗ và một trang giấy. Mọi thứ con người đã đo nằm ở một chỗ. Các chương trình nằm ở chỗ thứ hai. Những gì các chương trình làm ra nằm ở chỗ thứ ba. Trang ở trên cùng nói cái gì là cái gì. Một nhóm chuyên dạy tin học cho các nhà khoa học đã xem qua rất nhiều dự án và đi đến một hình dạng gần giống như thế. Họ đề nghị một thư mục cho dữ liệu thô, một cho kết quả, một cho chương trình, và một tệp tên là README, nghĩa là "hãy đọc tôi", vì người ta quả có đọc nó [@wilson2017].

Còn đây là thư mục thật của chương này.

::: figure fig:onc-tree {fig=f5-13-folder-tree width=1}
Dự án của chương này vẽ thành một cái cây. Các số đo có màu xám, các chương trình màu xanh lam, còn những tệp có khung nét đứt là do một chương trình làm ra.
:::

Các số đo trong @fig:onc-tree là 18 lần đo enzyme mà bạn đã biết từ @sec:cur-eighteen-runs. Chúng nằm dưới `data`, và ngoài chúng ra, không gì trong cả cuốn sách được phép ghi vào đó. Các chương trình nằm dưới `examples/F5`. Thư mục `made` thì hoàn toàn không có trong kho mã của cuốn sách này. Nó hiện ra trên đĩa của bạn khi bạn gõ lệnh, và tối nào bạn cũng có thể vứt nó đi.

## Con đường của một con số {#sec:onc-way}

Lấy một con số của bài báo, ví dụ $K_\mathrm{M} = 31$ µmol/L. Nó từ đâu ra? Hãy đi ngược lại. Một người đã gõ nó vào bảng. Trước đó một phép khớp đã in nó ra. Phép khớp có 18 lần đo và một chỗ bắt đầu. Các lần đo gồm những số đo độ hấp thụ, được đổi sang micromol nhờ một hằng số lấy từ đâu đó. Độ hấp thụ là ánh sáng rơi vào một máy dò, trước máy dò có một cuvet, và trong cuvet có một dung dịch mà ai đó đã pha vào một buổi sáng.

::: figure fig:onc-way {fig=f5-13-map-of-one-number width=1}
Con đường của một con số, từ cuvet đến trang giấy, và năm chỗ nó có thể bị lạc.
:::

Ở mỗi chỗ trong năm chỗ của @fig:onc-way, một điều nhỏ bị quên: đó là cuvet nào, số đo đầu tiên đã bị bỏ đi, hằng số nào đã được dùng, phép khớp bắt đầu ở đâu, và có người đã làm tròn. Không điều nào trong đó là sai lầm. Chỉ là không ai ghi lại. Rồi một người thứ hai tìm ra một con số khác, và không cách nào biết được vì sao.

::: definition def:onc-provenance (Lai lịch) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Lai lịch** của một con số là con đường của nó: nó đến từ những số đo nào, những chương trình nào với những mức chỉnh nào đã xử lí chúng, theo thứ tự nào, và ai đã làm việc đó, lúc nào.
:::

Trong nghề buôn tranh cổ, người ta cũng hỏi đến lai lịch. Một bức tranh có giá hơn khi bạn biết từng năm một, kể từ ngày nó được vẽ, nó đã treo trong nhà ai. Có một khoảng trống bốn mươi năm ư? Thế thì sẽ có người hỏi chuyện gì đã xảy ra trong khoảng ấy. Với các con số cũng vậy, chỉ khác là chẳng ai trả tiền cho chúng.

Bạn đã biết điều này rồi chăng? Ở F1 bạn đã ghi nó bằng tay, trong cuốn sổ có đánh số trang (@def:nbk-laboratory-notebook). Ở Chương 3 nó là tấm thẻ đi cùng một tệp (@def:fil-metadata). Siêu dữ liệu kể về các số đo. Lai lịch còn kể cả những gì đã xảy ra với chúng sau đó.

## Làm ra hay đo được? {#sec:onc-made}

Đĩa đã đầy. Bạn được xoá những tệp nào? Người ta thường nhìn kích thước, nhìn ngày tháng, hay nhìn tên. Có một câu hỏi hay hơn, và nó chỉ có hai câu trả lời. *Một con người đã đo cái này, hay một chương trình đã làm ra nó?*

::: figure fig:onc-made {fig=f5-13-made-or-measured width=1}
Hai cái hộp. Những gì trong hộp bên trái chỉ xảy ra một lần. Những gì trong hộp bên phải lại xảy ra khi bạn gõ lệnh.
:::

Enzyme của lần đo 403 đã được pha vào một ngày ở Liège, và phút ấy đã qua. Nếu các số đo mất đi, không chương trình nào mang chúng về được. Đồ thị của lần đo 403 lại là chuyện khác: một lệnh thôi, và nó có lại đó. Vì vậy hai cái hộp trong @fig:onc-made cần hai kiểu chăm sóc. Hãy khoá hộp thứ nhất. Hãy đổ hộp thứ hai đi thường xuyên, vì như thế bạn sẽ sớm nhận ra nếu không đổ đầy lại được.

::: law law:onc-made-files (Thứ do chương trình làm ra thì bỏ đi được) {lean="none: một quy tắc làm việc, không phải một mệnh đề toán học"}
Một tệp do chương trình làm ra có thể xoá đi, nếu chương trình và mọi thứ nó đọc vẫn được giữ. Một tệp do con người đo hoặc viết ra thì không.
:::

Quy tắc này có một chữ nhỏ, chữ *nếu*. Giả sử bạn đã dùng chuột dời một nhãn trong đồ thị đã xong, vì nó nằm đè lên một điểm. Việc ấy mất mười giây. Bây giờ đồ thị không còn là thứ do chương trình làm ra nữa. Nó nửa được làm ra, nửa được viết tay, và mười giây ấy không nằm trong danh sách của ai cả. Nếu bạn xoá nó, chỗ đặt nhãn cũng mất. Nếu bạn giữ nó, không chương trình nào biết chuyện này, và phiên bản sau lại đặt nhãn đè lên điểm. Bạn làm gì đây? Hãy đưa cái nhãn vào chương trình. Việc này mất mười phút, một lần thôi.

Vậy bản thân một chương trình là thứ làm ra hay đo được? Con người đã viết nó, nên nó thuộc về hộp bên trái, cùng với cuốn sổ, tấm thẻ và lời văn của bản báo cáo. Chỉ có thư mục thứ ba là được tự do.

## Trang đầu {#sec:onc-first-page}

Một người lạ mở thư mục của bạn. Cô ấy chưa từng gặp bạn, và bạn đang ngủ ở phía bên kia trái đất. Cô đọc gì trước tiên? Trang ở trên cùng. Trang ấy nên nằm gọn trong một màn hình và trả lời năm câu hỏi.

::: figure fig:onc-first-page {fig=f5-13-first-page-of-a-folder width=1}
Trang đầu của dự án, cùng năm câu hỏi mà nó trả lời. Đó là một tệp văn bản thuần.
:::

1. *Đây là cái gì?* Một câu, có tên chất và tên đại lượng.
2. *Cái gì ở đâu?* Mỗi thư mục một dòng.
3. *Làm ra kết quả bằng cách nào?* Chính lệnh ấy, đúng như khi gõ.
4. *Phải ra cái gì?* Một con số để cô ấy so sánh.
5. *Tôi được làm gì với nó, và phải nêu tên ai?* Giấy phép, và nguồn. Đó là chuyện của @sec:onc-licence.

Hầu hết các trang đầu đều thiếu câu 4, mà đó lại là thứ một người lạ cần hơn mọi thứ còn lại. Nếu chương trình in ra $K_\mathrm{M} = 24{,}9$ trên màn hình của cô, thế có đúng không? Cô không thể biết, trừ khi bạn đã nói với cô rằng trên máy bạn nó là 30,2.

Trang ấy nên dài bao nhiêu? Dài đến mức người ta còn đọc. Trang trong @fig:onc-first-page có mười lăm dòng, và viết nó lâu hơn viết vài chương trình trong số này. Nếu bạn thấy phải giải thích một tệp đến nửa trang, thì có lẽ tệp ấy đã mang cái tên không đúng.

::: figure fig:onc-check-folder {fig=f5-13-check-folder width=1}
Dùng cho phần tự kiểm tra: thư mục bịa ra của một người đã đo điểm nóng chảy của năm acid.
:::

::: check chk:a-folder-that-explains-itself
1. Trong @fig:onc-check-folder, những tệp nào được xoá và những tệp nào không? Có một tệp là ca khó. Hãy nói bạn sẽ hỏi gì.
2. Một người bạn chỉ giữ đồ thị của một lần đo, vì "mọi điểm đều nằm trong đó rồi". Cái gì đã mất?
3. Trang đầu viết: "Hãy chạy chương trình trong thư mục." Hai câu hỏi nào trong năm câu vẫn còn bỏ ngỏ?
4. Một cái bảng do chương trình làm ra, rồi một người sửa một lỗi gõ trong đó. Bây giờ nó thuộc về hộp nào, và bạn chữa chuyện này ra sao?
:::

Vậy là thư mục đã có hình dạng. Nhưng một hình dạng chỉ là một tấm ảnh: nó cho thấy mọi thứ của ngày hôm nay. Công việc vẫn tiếp tục, và ngày mai con số đã khác. Nó đổi từ lúc nào?
