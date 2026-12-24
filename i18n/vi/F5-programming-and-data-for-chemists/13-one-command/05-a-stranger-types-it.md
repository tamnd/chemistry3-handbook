---
title: Một người lạ gõ lệnh
source: content/F5-programming-and-data-for-chemists/13-one-command/05-a-stranger-types-it.md
source_hash: 2df82404
translator: agent:vi-2026-12
reviewed_by: ""
---

Minh có một máy tính mới. Bạn đưa cho cậu ấy thư mục trong một chiếc USB, bạn nói "dễ lắm", rồi đi pha một tách trà. Khi bạn quay lại, cậu đã viết một dòng lên tờ giấy: *Go là cái gì?*

Bạn đã quên mất chuyện ấy. Máy của bạn có nó lâu đến mức nó giống như một phần của cái bàn.

## Người lạ trước cửa {#sec:onc-stranger}

Việc gì ngày nào bạn cũng làm rồi sẽ thành vô hình. Bạn biết phải đứng ở thư mục nào khi gõ lệnh. Bạn biết lần khởi động đầu tiên mất một lúc. Bạn biết có một tệp phải mở bằng tay. Không điều nào trong số đó nằm trong thư mục, và ngồi nghĩ thì bạn không tìm ra được, vì bạn không biết là mình biết. Chỉ có một cách: hãy nhìn một người không biết.

::: figure fig:onc-stranger {fig=f5-13-stranger-at-the-door width=1}
Một người bạn, một máy tính mới, và danh sách những gì trục trặc trong mười lăm phút đầu. Mỗi dòng trong danh sách là một dòng còn thiếu trên trang đầu. Danh sách này do chúng tôi bịa ra.
:::

Trục trặc nào hay gặp nhất? Nhóm đã chạy 9000 chương trình có xem các lỗi. Một chương trình của người khác bị thiếu, hoặc có đó nhưng ở một phiên bản khác. Một thư mục mang tên khác hoặc nằm ở chỗ khác. Một kết quả không ghi ra được. Chương trình đòi một thứ chỉ tồn tại trong bộ nhớ của chiếc máy tính đầu tiên [@trisovic2022]. Lỗi nào bạn cũng đoán trước được, vậy mà cứ bốn chương trình thì ba chương trình dừng lại.

::: misconception mis:onc-runs-on-mine (Nó chạy trên máy tôi, vậy là nó chạy)
*Ý nghĩ:* Sáng nay tôi đã kiểm tra. Nó chạy không có lỗi nào. Vậy ai cũng dùng được.

*Điều đúng:* Bạn đã kiểm tra chương trình *cùng với* máy tính của bạn. Trong số các chương trình ở kho công khai, cứ một trăm thì khoảng 25 chạy được nguyên như thế, và 40 sau một chút dọn dẹp, mà chương trình nào cũng có một tác giả từng thấy nó chạy [@trisovic2022]. Muốn kiểm tra chương trình không kèm máy của bạn, hãy lấy một máy khác. Nếu không có, hãy tạo một thư mục mới, chỉ đặt vào đó những gì bạn muốn cho đi, rồi bắt đầu từ đó. Như thế đã tìm ra một nửa số trục trặc ở @sec:onc-stranger.
:::

::: figure fig:onc-error-same-computer {fig=f5-13-error-same-computer width=1}
Ý nghĩ sai và ý nghĩ tốt hơn. Ở bên trái, chương trình dựa vào những thứ nằm ngoài thư mục. Ở bên phải, tất cả đều nằm bên trong, hoặc được nêu tên trên trang đầu.
:::

Có những trục trặc chữa được trong một phút. Hãy viết các đường dẫn bắt đầu từ thư mục của dự án, như `../data/P4/frere-enzyme`, và không bao giờ viết một đường dẫn bắt đầu bằng tên đĩa của bạn. Hãy ghi các phiên bản vào một tệp. Hãy đọc mọi đầu vào từ một tệp, và đừng lấy gì từ trí nhớ của bạn. Khi ấy, danh sách của hai người trong @fig:onc-stranger đã ngắn hơn.

## Một máy khác, từng chữ một {#sec:onc-other-machine}

Ở @sec:onc-fixed chúng tôi đã hứa một phép thử. Một bộ xử lí có thể nhân và cộng trong một bước, hoặc trong hai bước, và chữ số cuối cùng có thể phụ thuộc vào điều đó. Năm tệp của chúng ta có giữ nguyên không?

Chúng tôi đã xem theo hai cách. Trước hết, chúng tôi bảo Go làm chương trình cho các bộ xử lí mới hơn của cùng một họ, để nó được phép nhân và cộng trong một bước ở những dòng cho phép. Năm tệp ra với đúng năm tổng kiểm tra trong sách.

Sau đó chúng tôi lấy họ lớn kia, arm64. Nó nằm trong gần như mọi điện thoại và trong nhiều máy tính xách tay. Go làm được một chương trình cho bộ xử lí không có ở đó: hai mức chỉnh `GOOS=linux GOARCH=arm64` đứng trước `go build`. Trong chương trình làm ra, chúng tôi tìm thấy 56 lệnh vừa nhân vừa cộng trong một bước, và 31 lệnh trong đó thuộc về các gói của tập sách này. Để thử, chúng tôi không dùng một máy tính thật thuộc loại này. Chúng tôi chạy chương trình trong một *trình giả lập*, một chương trình đóng vai một bộ xử lí khác, từng lệnh một. Việc đó chậm. Thứ vốn chỉ mất vài giây đã mất mười hai phút trên một máy chủ đang bận. Dòng cuối cùng đúng là dòng chúng tôi mong:

```text
5 files made, and all have the checksums of the book
```

Vậy các chữ số cuối của những con số bên trong có thể khác nhau, nhưng không khác biệt nào lọt đến một chữ số được in. Đây là một phép thử chứ không phải lời bảo đảm. Trình giả lập không phải là một chiếc điện thoại, và với những số đo khác, một giá trị có thể nằm đúng ở ranh giới giữa hai chữ số in ra. Vì thế lần nào chương trình cũng so sánh, chứ không tin lời chúng tôi.

## Nếu mất máy tính thì sao? {#sec:onc-homes}

Bây giờ đến một chuyện kém vui hơn. Chiếc túi đựng máy tính của bạn bị bỏ quên trên xe buýt.

::: example ex:onc-loss (Mười phút, một ngày, hay không bao giờ)
Hãy lập danh sách những gì có trên đĩa, và ghi cạnh mỗi dòng xem mất bao lâu thì bạn có lại nó.

- *Mười phút.* Năm tệp mà lệnh làm ra. Các chương trình, nếu có một bản sao của lịch sử nằm trên một máy khác. Các số đo enzyme, vì chúng có một kho lưu trữ và một con số.
- *Một hai ngày.* Các chương trình của tuần vừa rồi, nếu từ đó đến nay bạn chưa chép lịch sử. Bạn vẫn còn biết mình đã viết gì. Các mức chỉnh của máy tính.
- *Không bao giờ.* Các số đo mà chính bạn đã đo hôm thứ ba, trước khi có ai khác giữ chúng. Trang sổ mà bạn chỉ chụp ảnh lại. Lí do vì sao bạn bỏ đi một số đo, nếu bạn không ghi nó ở đâu cả.

Phần thứ ba của danh sách thì ngắn, và nó chính là @law:onc-made-files đọc ngược từ dưới lên. Nó nói cho bạn biết phải chép cái gì trước tiên, ngay tối nay.
:::

Chuyện ấy có hay xảy ra không? Một công ty giữ cho khoảng 300 000 chiếc đĩa luôn chạy và đếm những chiếc bị hỏng. Năm 2024, con số là 1,57 phần trăm trong một năm [@backblaze2025]. Nghe thì ít. Nhưng những chiếc đĩa này đứng yên trong một căn phòng mát, không ai đánh rơi, không ai bỏ quên chúng trên xe buýt. Và công ty còn thêm một câu an ủi khô khan: nếu bạn có đúng một chiếc đĩa và nó hỏng, thì tỉ lệ hỏng của riêng bạn là 100 phần trăm. Họ khuyên lúc nào cũng phải có một bản sao, và phải thử bản sao ấy.

::: figure fig:onc-homes {fig=f5-13-three-homes width=1}
Ba ngôi nhà cho một thư mục, và những gì mỗi ngôi nhà vượt qua được. Dấu chéo nghĩa là bản sao ấy cũng mất.
:::

Ba ngôi nhà trong @fig:onc-homes có những kẻ thù khác nhau. Chiếc đĩa thứ hai để trong cùng chiếc túi thì đi mất cùng chiếc túi. Chiếc đĩa thứ hai để ở nhà thì thoát được vụ xe buýt mà không thoát được một đám cháy. Một kho lưu trữ thoát được cả hai, và nó sống lâu hơn cả bạn. "Và phải thử" là phần người ta hay quên: một bản sao chưa ai từng mở chỉ là một niềm hi vọng. Bây giờ thử rất dễ. Hãy chép thư mục trở lại một chỗ trống, rồi gõ một lệnh duy nhất ấy.

::: misconception mis:onc-safe-on-my-laptop (Dữ liệu của tôi an toàn trong máy tính của tôi)
*Ý nghĩ:* Tôi có tệp ấy. Nó nằm trên đĩa của tôi, và tôi biết ở đâu. Khi có người hỏi, tôi sẽ gửi.

*Điều đúng:* Một nhóm đã hỏi xin dữ liệu từ tác giả của 516 bài báo. Các bài báo đã được 2 đến 22 năm. Cứ thêm một năm tuổi, tỉ số giữa dữ liệu còn và dữ liệu mất giảm 17 phần trăm. Với các địa chỉ thư, tỉ số giữa còn dùng được và không dùng được giảm 7 phần trăm mỗi năm [@vines2014]. Không ai giận dữ vứt dữ liệu đi cả. Người ta đổi máy tính, chiếc USB để đâu đó, bạn sinh viên đã ra trường. Trong @fig:onc-error-safe, bạn thấy một tệp mất đi thế nào mà không cần tai nạn nào. Cách chữa là một ngôi nhà thứ hai và một ngôi nhà thứ ba (@sec:onc-homes).
:::

::: figure fig:onc-error-safe {fig=f5-13-error-safe-on-my-laptop width=1}
Một tệp trong một chiếc máy tính, và những gì xảy ra với nó trong mười năm khi chẳng có chuyện gì xấu xảy ra. Câu chuyện này do chúng tôi bịa ra.
:::

## Một con số ở lại {#sec:onc-number}

Một kho lưu trữ dành cho dữ liệu nghiên cứu làm hai việc mà trang web của riêng bạn không làm. Nó hứa giữ các tệp nguyên như cũ. Và nó cho chúng một con số, gọi là DOI. Con số đã in trên giấy thì không sửa được nữa. Vì vậy con số giữ nguyên, và nếu các tệp chuyển sang một máy khác thì chỉ mục ghi đằng sau con số được sửa [@wikipediadoi2026].

::: figure fig:onc-number {fig=f5-13-number-that-stays width=1}
Một địa chỉ và một con số, sau hai mươi năm. Địa chỉ dẫn đến một cánh cửa không còn ở đó nữa. Con số thì hỏi một danh sách xem hôm nay cánh cửa ở đâu.
:::

Các lần đo enzyme mang số 10.5281/zenodo.10059024. Hãy gõ `https://doi.org/` đằng trước nó, và bạn đến nơi. Nếu xem trong bài báo, bạn sẽ thấy một số khác, 10.5281/zenodo.7528423. Một trong hai số bị sai chăng? Không. Kho lưu trữ có một số cho mỗi phiên bản của các tệp, và một số nữa cho tất cả gộp lại, số này luôn dẫn đến phiên bản mới nhất. Bài báo ghi loại thứ hai. Để dựng lại, bạn cần loại thứ nhất, vì "mới nhất" thì ngày mai có thể là một tệp khác. Bản sao của chúng tôi là phiên bản 4.

## Tôi được làm gì với nó? {#sec:onc-licence}

Bây giờ thư mục đã ở trên mạng, ai cũng mở được, vậy ai cũng dùng được. Có đúng thế không?

Không. Điều một người viết ra thuộc về người ấy ngay từ phút đầu tiên, và không cần phải nói gì mới được như thế. Nếu bạn cho đi một chương trình mà không viết một chữ nào về quyền, thì người khác được xem, nhưng không được chép, sửa hay chuyển tiếp [@choosealicense2026]. Phần lớn đó không phải là ý bạn. Bạn muốn làm điều tốt. Vậy hãy viết một câu nói rõ điều gì được phép. Một câu như thế là một *giấy phép*, và bạn không phải tự nghĩ ra nó. Đã có những giấy phép soạn sẵn.

::: figure fig:onc-licence {fig=f5-13-licence-ladder width=1}
Bốn bậc, từ "cấm tất cả" đến "tự do hoàn toàn", cho văn bản, hình ảnh và dữ liệu. Ở mỗi bậc, dòng chữ nói một người lạ được làm gì.
:::

- *Không nói gì.* Người khác được đọc. Mọi việc còn lại họ phải hỏi bạn, và mười năm nữa chẳng ai biết phải hỏi ai.
- *CC BY-SA.* Người khác được chia sẻ và sửa đổi, cả để kiếm tiền, nếu họ nêu tên bạn, và nếu bản của chính họ mang cùng giấy phép ấy [@ccbysa2026].
- *CC BY.* Người khác được chia sẻ và sửa đổi, nếu họ nêu tên bạn và nói mình đã sửa gì [@ccby2026]. Các số đo enzyme mang giấy phép này.
- *CC0.* Bạn từ bỏ những quyền mà luật cho phép bạn từ bỏ. Không ai phải hỏi, và không ai buộc phải nêu tên bạn [@cczero2026]. Họ vẫn nên nêu tên bạn, vì người đọc muốn biết con đường của một con số. Đó là một nếp đẹp, không phải luật.

Giữa chúng còn những bậc khác. Cuốn sách này mang một trong số đó, CC BY-NC-SA: hai chữ NC nghĩa là không ai được bán nó. Với chương trình, người ta dùng những giấy phép khác, soạn riêng cho chương trình. Các chương trình của cuốn sách này mang giấy phép MIT: bạn muốn làm gì với chúng cũng được, hãy giữ lại dòng thông báo có tên tác giả, và đừng trách tác giả nếu có gì hỏng [@mitlicense2026].

Chúng tôi là người làm hoá học chứ không phải luật sư, và mỗi nước khác nhau ở chi tiết, ví dụ ở chỗ một bảng số thuần tuý có thuộc về ai không. Khi chuyện này quan trọng, hãy hỏi một người am hiểu. Thư viện thường có một người như vậy.

## Tám dòng trước khi trao tay {#sec:onc-hand-over}

::: algorithm alg:onc-hand-over (Trước khi bạn cho nó đi)
1. Các tệp thô có đủ, không bị sửa, kèm tổng kiểm tra.
2. Trang đầu trả lời năm câu hỏi.
3. Các phiên bản đã được ghi ra, và hạt giống có trong chương trình hoặc trong lệnh.
4. Một lệnh làm ra mọi kết quả, và hôm nay tôi đã xoá chúng rồi làm lại.
5. Trong đó không có mật khẩu, không có tên người nào, không có đường dẫn nào trên đĩa của tôi, trong lịch sử cũng không.
6. Có một giấy phép, và mọi người có công trình được tôi dùng đều được nêu tên.
7. Có bản sao ở ít nhất hai chỗ, và tôi đã mở thử bản thứ hai.
8. Một người không phải tôi đã gõ lệnh.
:::

Bảy dòng trong số đó, bạn tự làm được vào một tối yên tĩnh. Dòng thứ tám tốn của bạn một tách trà và một chút tự ái, và nó đáng giá hơn cả bảy dòng kia. Mấy trang sau có một bài thực hành cho nó.

::: figure fig:onc-check-licence {fig=f5-13-check-licence width=1}
Dùng cho phần tự kiểm tra: năm thứ có người tìm thấy trên mạng, và những gì ghi bên cạnh. Chúng do chúng tôi bịa ra.
:::

::: check chk:a-stranger-types-it
1. Hãy nhìn @fig:onc-check-licence. Bạn muốn in bức hình vào một cuốn sách giáo khoa để bán. Trong năm thứ ấy, thứ nào bạn được dùng mà không phải hỏi, và bạn phải viết gì?
2. Vì sao thử lệnh trong một thư mục thứ hai trên chính máy của bạn vẫn chưa đủ? Hãy nêu một trục trặc mà cách này tìm ra và một trục trặc mà nó không tìm ra.
3. Bạn có một máy tính xách tay và một chiếc đĩa thứ hai, và cả hai nằm trong túi của bạn. Đó là mấy ngôi nhà?
4. Một bài báo viết: "Dữ liệu có thể xin từ các tác giả." Bài báo đã chín năm tuổi. Bạn nghĩ đến điều gì khi đọc câu này?
:::

Bạn đã đến cuối chuỗi. Một người lạ có thể lấy thứ bạn làm, làm lại nó, tìm ra sơ suất của bạn ở một cái nhãn, rồi cảm ơn bạn.
