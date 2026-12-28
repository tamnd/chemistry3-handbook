---
title: Bảng từ
source: content/F5-programming-and-data-for-chemists/99-back/04-f5-words.md
source_hash: 87c78ed5
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi dòng cho nghĩa dễ hiểu của một từ và chỗ giải thích từ ấy. Định nghĩa chính xác nằm ở chỗ đó. Cột cuối là từ tiếng Anh, vì phần lớn trang web và sách về môn này viết bằng tiếng Anh. Cả mười ba chương của tập này đã có bản tiếng Việt, nhưng chưa có thầy cô nào dạy bằng tiếng Việt kiểm tra các từ ở đây. Từ nào bạn không thấy ở đây thì có trong bảng tra cứu ở cuối sách, hoặc thuộc về Tập F1 hay F3.

## Những chương trình đầu tiên {#sec:f5-words-first}

| Từ | Nghĩa của nó | Đọc ở | Tiếng Anh |
| :------------------ | :-------------------------------------- | :--------------- | :-------------- |
| token | mẩu nhỏ nhất của một đoạn chữ mà vẫn có nghĩa | @def:hlo-token | token |
| bộ phân tích cú pháp | phần của chương trình tìm ra các phần của một đoạn chữ | @sec:hlo-pile | parser |
| bài kiểm thử đơn vị | một chương trình nhỏ hỏi một chương trình khác một câu đã biết đáp án | @def:tst-unit-test | unit test |
| dung sai | chỗ khác nhau mà bạn chấp nhận, định ra trước khi nhìn | @def:tst-near | tolerance |
| sai số làm tròn | phần bị mất vì cái hộp chỉ đủ chỗ cho khoảng 16 chữ số | @def:tst-rounding-error | rounding error |
| siêu dữ liệu | những điều phải biết về các con số mà bản thân không phải là một trong các con số ấy | @def:fil-metadata | metadata |
| JCAMP-DX | cách lưu một phổ thành một đoạn chữ tự nói mình là gì | @sec:fil-jcamp | JCAMP-DX |

## Con số từ đường cong {#sec:f5-words-curves}

| Từ | Nghĩa của nó | Đọc ở | Tiếng Anh |
| :------------------ | :-------------------------------------- | :--------------- | :-------------- |
| độ sáng | thứ còn lại của một màu trên bản sao màu xám | @def:plt-lightness | lightness |
| phép khớp phi tuyến | đi tìm tổng bình phương thấp nhất, từng bước một | @def:cur-nonlinear-fit | non-linear fit |
| giá trị đầu | lời đoán mà một phép khớp lấy làm chỗ bắt đầu | @def:cur-starting-value | starting value |
| cực tiểu giả | một thung lũng không phải là thung lũng thấp nhất | @def:cur-false-minimum | false minimum |
| quá khớp | mô hình chạy theo cả nhiễu | @def:cur-overfitting | overfitting |
| bootstrap | độ không đảm bảo có được bằng cách rút đi rút lại từ chính các lần đo của bạn | @def:cur-bootstrap | bootstrap |
| đường nền | tín hiệu vẫn sẽ có ở đó nếu không có pic | @def:pks-baseline | baseline |
| đường hạ thẳng đứng | nhát cắt thẳng xuống từ thung lũng giữa hai pic | @def:pks-perpendicular-drop | perpendicular drop |
| độ bất đối xứng của pic | nửa sau của pic chia cho nửa trước | @def:pks-asymmetry | peak asymmetry |
| biến đổi Fourier rời rạc | hỏi một dãy số đo xem trong đó có bao nhiêu phần của mỗi kiểu quay | @def:fou-dft | discrete Fourier transform |
| giao thoa đồ | ánh sáng ở đầu dò trong khi một tấm gương di chuyển | @def:fou-interferogram | interferogram |
| sự chồng phổ | sóng nhanh trông như chậm, vì bạn nhìn quá thưa | @sec:fou-step | aliasing |
| hàm cửa sổ | các trọng số giúp một bản ghi kết thúc êm | @sec:fou-three-windows | window function |
| làm trơn | mỗi số đo hỏi các số đo bên cạnh, và trả giá bằng độ sắc nét | @sec:fou-neighbours | smoothing |

## Mô hình khi chạy và khi đứng yên {#sec:f5-words-models}

| Từ | Nghĩa của nó | Đọc ở | Tiếng Anh |
| :------------------ | :-------------------------------------- | :--------------- | :-------------- |
| phương pháp ẩn | một bước dùng độ dốc ở chỗ nó đáp xuống | @sec:mny-from-the-end | implicit method |
| điều khiển độ dài bước | chương trình tự chọn độ dài của bước tiếp theo | @sec:mny-two-halves | step size control |
| cấu tử | một trong vài viên gạch mà từ đó viết ra được mọi dạng chất | @def:eqc-component | component |
| số giả ngẫu nhiên | trông như ngẫu nhiên mà do một quy tắc làm ra | @def:rnd-pseudorandom | pseudorandom number |
| hạt giống | con số mà quy tắc ấy lấy làm chỗ bắt đầu | @def:rnd-seed | seed |
| phương pháp Monte Carlo | nhiều trường hợp ngẫu nhiên, và câu trả lời lấy từ trung bình và độ phân tán của chúng | @sec:rnd-many-cells | Monte Carlo method |
| quy tắc Metropolis | đi xuống thì luôn luôn, đi lên thì thỉnh thoảng | @sec:rnd-metropolis | Metropolis rule |

## Phân tử làm dữ liệu {#sec:f5-words-data}

| Từ | Nghĩa của nó | Đọc ở | Tiếng Anh |
| :------------------ | :-------------------------------------- | :--------------- | :-------------- |
| bảng láng giềng | cho biết mỗi nguyên tử nối với những nguyên tử nào | @sec:gph-neighbours | table of neighbours |
| số vòng | số liên kết trừ số nguyên tử cộng số mảnh | @thm:gph-ring-count | ring count |
| giao diện lập trình ứng dụng | những câu hỏi mà một máy chủ trả lời cho một chương trình | @def:dbs-api | application programming interface |
| lai lịch | con đường của một con số, từ tệp đầu tiên đến chữ số cuối cùng | @def:onc-provenance | provenance |
| quản lí phiên bản | giữ lại mọi trạng thái của một thư mục, mỗi bước kèm một câu | @sec:onc-beads | version control |
| tổng kiểm tra | một con số ngắn, đổi ngay khi một kí tự của tệp đổi | @def:onc-checksum | checksum |
