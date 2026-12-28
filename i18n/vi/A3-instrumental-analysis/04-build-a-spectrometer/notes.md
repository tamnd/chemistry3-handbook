---
title: Ghi chú
source: content/A3-instrumental-analysis/04-build-a-spectrometer/notes.md
source_hash: 5194f4a4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Những từ mỗi sách dùng một khác

::: note {for=teachers}
- *Bề rộng dải phổ, độ phân giải, bề rộng khe.* Chương này gọi *bề rộng dải phổ* là bề rộng ở nửa chiều cao của tấm ảnh mà một bước sóng duy nhất tạo ra. Một số nhà sản xuất in *bề rộng khe* tính bằng nanômét, và họ muốn nói cùng một điều. *Độ phân giải* được dùng cho hiệu nhỏ nhất còn nhìn thấy được, và cũng được dùng cho tỉ số của bước sóng với hiệu ấy. Hãy hỏi xem người ta muốn nói điều nào.
- *Máy đo phổ, máy đo quang phổ, kính quang phổ, máy chụp quang phổ.* Chúng tôi gọi mọi máy cho ra con số theo bước sóng là *máy đo phổ*. Cái hộp để nhìn phổ của Tập P1 đã thành một máy đo phổ khi nó có một thang đo kèm sai số.
- *Bậc.* Nhiều sách viết quy tắc với $n$. Chúng tôi dùng $m$, vì $n$ dùng để đếm mol.
:::

::: note {for=teachers}
Một lớp học có thể đóng vai cách tử mà không cần ánh sáng. Mười em đứng thành một hàng, mỗi em cách nhau một bước. Mỗi em có một tấm bìa quay như mặt đồng hồ, một vòng cho một bước sóng. Giáo viên hô một đoạn đi thêm, chẳng hạn một phần tư sóng cho mỗi bước. Mỗi em vặn kim của mình nhanh hơn em bên cạnh một phần tư vòng. Rồi cả mười mũi tên được vẽ nối đuôi nhau lên bảng. Với những vòng trọn, chúng thành một mũi tên dài, còn với các phần tư, chúng đi quanh một hình vuông rồi trở về chỗ cũ. Chưa ai thử trò này.
:::

::: note {for=parents}
Tấm phim vô hại. Thứ có thể gây hại là ánh sáng mà người ta nhìn qua nó. Nếu một em nhỏ đã làm cái hộp, xin hãy cất nó và tấm phim xa cửa sổ có nắng, và cùng em đọc các quy tắc ở @sec:a3-light trước buổi tối đầu tiên.
:::

## Các con số của chúng tôi

- **Cái hộp** dài 300 mm, có khe 0,5 mm và tấm phim có 500 khe trong một milimét. Mọi vị trí và bề rộng đều do một chương trình tính từ quy tắc của cách tử, và các số chính được tính lại lần thứ hai bằng tay.
- **Tấm phim.** Chúng tôi không có số đo nào về khoảng cách khe của loại phim bán cho trường học. Con số 1 phần trăm ở @ex:grt-own-error là giả định của chúng tôi.
- **Một vạch đã biết.** Sai số còn lại khoảng 4 nm đến từ hai lần đọc vị trí, mỗi lần đúng đến 0,5 mm. Sai số của chiều dài gần như mất đi, vì khoảng cách khe được tính với cùng chiều dài sai ấy.
- **Một dải qua một cái khe.** Dải của chất là một đường cong hình chuông theo độ hấp thụ, và ánh sáng của khe là một hình tam giác. Các phần ánh sáng được cộng lại, và độ hấp thụ được tính từ tổng ấy. Với tỉ số một phần mười, chúng tôi được phần hụt 0,5 phần trăm, và @sec:bee-slit có cùng con số ấy từ một bài báo.
- **Tệp mở** có 11 441 điểm [@nguyenlamp2025]. *Chỗ giữa* của một vạch nằm chính giữa hai vị trí ở nửa chiều cao, và chiều cao được tính từ điểm thấp nhất trong vòng 1,5 nm. *Điểm cao nhất* là đỉnh của một trung bình lấy trên mười một điểm cạnh nhau. Các quy tắc này nằm trong một chương trình ở `data/A3/mercury-lamp-open`.
- **Các vạch đã biết** của thuỷ ngân lấy từ Bảng 2 của một bài báo về một máy ảnh [@barreto2019], nơi các tác giả dùng chúng với cùng mục đích. Các vạch của natri lấy từ bộ sưu tập của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ [@sansonetti2005].
- **Hai vạch vàng của tệp** rộng 0,44 và 0,46 nm. Những người dựng máy tìm được 0,22 nm trong một bức ảnh đơn. Chúng tôi không biết vì sao trong tệp chúng rộng gấp đôi.
- **Bài thực hành với cái hộp** được lập kế hoạch trên giấy. Chưa có người nào làm nó, và không con số nào trong đó được đo thật.

## Điều chúng tôi không đọc được

Bài báo của Ivanjek và các đồng tác giả, chúng tôi chỉ biết qua phần tóm tắt [@ivanjek2015]. Một bài báo năm 2022 về việc dạy học bằng máy đo phổ tự làm có tên hợp với chương này, nhưng chúng tôi không mở được, nên không trích dẫn nó.

## Một câu hỏi còn mở

Một cái hộp bìa có thể tốt đến đâu? Các phép tính nói rằng khe 0,1 mm cùng một vạch đã biết sẽ cho bề rộng dải phổ 0,6 nm. Nhưng khi ấy ánh sáng yếu, bìa cong đi khi không khí ẩm, và điện thoại dịch chuyển thấu kính trong lúc tìm độ nét. Chúng tôi không biết thứ nào trong số này sẽ chặn bạn lại trước. Một loạt hai mươi bức ảnh của một vạch, chụp trong hai buổi tối, sẽ trả lời được, và có vẻ chưa ai công bố một loạt như thế cho một cái hộp như vậy. Cũng có thể chúng tôi đã bỏ sót.

## Chương này dẫn đến đâu

Chương 5 đặt đầu dò ở bên cạnh chùm sáng. Chương 6 gặp những vạch hẹp đến mức ngọn đèn phải làm việc thay cho cái khe. Chương 7 bỏ hẳn cái khe đi. Trong Chương 13, bốn con số của bạn là những dòng đầu tiên của một cái bảng, nơi một phương pháp cho thấy nó làm được gì. Vì sao các phân tử có màu thì xem Tập P5 và Tập A2.

## Hãy trò chuyện

1. Những người dựng cái máy mở đã công bố một tệp để người khác tìm được lỗi của họ. Họ mất gì, và mọi người được gì?
2. Một cái máy cho thấy ba chữ số cho đến độ hấp thụ 3, mà trần của nó ở 2. Nhà sản xuất có nói dối không?
3. Bạn chỉ có tiền cho một thứ: một cái khe mảnh hơn, một cái hộp tối hơn hoặc một máy ảnh tốt hơn. Trước khi chọn, bạn đo điều gì trước?
