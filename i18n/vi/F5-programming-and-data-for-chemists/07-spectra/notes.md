---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/07-spectra/notes.md
source_hash: 66188122
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Albert Michelson làm ra thiết bị có hai đường cho ánh sáng vào những năm 1880, và năm 1887 ông cùng Edward Morley dùng nó để tìm chuyển động của Trái Đất [@wikipediamichelson2026]. Hồi ấy không ai biến nổi một bản ghi dài thành phổ trong một thời gian chấp nhận được. Những máy hồng ngoại rẻ tiền đầu tiên, của những năm 1950, vẫn còn dùng lăng kính [@wikipediaftir2026]. Cái còn thiếu là cách tính.

Cách tính ấy đến năm 1965, với bài báo của James Cooley và John Tukey [@cooley1965]. Trước họ đã có người tìm ra cách nhanh, trong đó có Gordon Danielson và Cornelius Lanczos năm 1942 cho ảnh chụp bằng tia X, và Gauss năm 1805 [@wikipediafastfourier2026]. Một năm sau, Janine Connes công bố các phổ của Sao Kim với độ phân giải một phần mười cm⁻¹ [@wikipediaftir2026]. Abraham Savitzky và Marcel Golay trao cho các nhà hoá học những trọng số của mình năm 1964 [@savitzky1964], còn Jean Steinier, Yves Termonia và Jules Deltour sửa các bảng năm 1972 [@steinier1972]. Chúng tôi chưa mở các bài báo của năm 1964, 1965 và 1972. Điều chúng tôi nói về chúng lấy từ các bài bách khoa [@wikipediasavitzky2026].
:::

## Dành cho thầy cô

::: note {for=teachers}
Chương này cần bút chì và không cần máy tính. Hãy bắt đầu với tám con số trên bảng, và giao cho mỗi nhóm một trong tám câu hỏi. Khi cả tám tổng đứng cạnh nhau, sẽ có em hỏi vì sao 5, 6 và 7 lặp lại các số kia, và đó chính là @exr:fou-why-a-mirror.

Ý khó nhất là thiết bị chưa bao giờ thấy cái phổ. Chúng tôi không biết nghiên cứu nào về điều này, nên đã dựng chương theo phỏng đoán của mình về chỗ người học hay lạc. Cuối buổi, xin hỏi: "Ai đã quyết định vạch này rộng bao nhiêu?" Trong câu trả lời có một tấm gương, một cửa sổ và một con người.

Hãy để người học viết ra dự đoán về sóng 90 vòng trước khi mở @sec:fou-step. @lab:fou-wheel-on-film cho thấy cũng điều ấy mà không cần con số. Xin giữ bài đó trên giấy: ánh sáng nhấp nháy nguy hiểm cho một số người. Cả hai bài thực hành đều chưa có người nào làm thử.

Nếu tiết học ngắn, hãy lấy @sec:fou-multiply-and-add, @sec:fou-step và bài thực hành bằng giấy. Cách làm trơn bằng parabol cũng có người phê bình, và có một bài báo hay, mở cho mọi người, dành cho học sinh muốn đọc thêm [@schmid2022]. Bài ấy cho thấy nhiễu nhanh lọt qua được các trọng số này, và chúng tệ nhất ở hai đầu của đường cong.
:::

## Các con số lấy từ đâu

- *Tám số đo.* Tự tính, từ hai sóng cao 1 và 0,5, làm tròn đến ba chữ số sau dấu phẩy.
- *Kết quả in ra.* Tất cả đều lấy từ những lần chạy các tệp trong `examples/F5`. Một chương trình thứ hai, dùng một thư viện khác, đã tính lại các phép biến đổi và các cửa sổ, và kết quả khớp nhau.
- *Vạch và cửa sổ.* Độ rộng và chân được tính từ công thức của ba cửa sổ. Một tập tài liệu cho người dùng máy hồng ngoại ghi 22 phần trăm cho hộp và gần như cùng các độ rộng ấy [@herres1984].
- *Cái đèn trong @fig:fou-opening.* Vị trí của các khoảng trống là số đo thật [@nistco2vib2026]. Ánh sáng của đèn, độ rộng và độ sâu của các khoảng trống là bịa ra.
- *Bản ghi của bài thực hành.* Tính từ ba vạch và nhiễu. Chương trình làm ra nó nằm trong thư mục của các hình, và dòng đầu của tệp có ghi "computed", nghĩa là do máy tính tính ra.
- *Ethanol.* Tiếng ngân trong @fig:fou-problem-ethanol là tiếng ngân tính ra ở F1, với vị trí các nhóm lấy từ một cơ sở dữ liệu [@bmse000297].
- *Bịa ra.* Mọi pic, mọi lượt quét, bài báo có hai pic, tia lửa điện, và gợn rung của điện lưới trong các bài tập.

## Từ đây đi tiếp

Độ rộng của một vạch sẽ trở lại ở bất cứ nơi nào mà bản ghi có lúc phải dừng. Trong cộng hưởng từ hạt nhân, tiếng ngân tự lịm đi, còn khi làm việc với tia X, tinh thể chỉ lớn chừng ấy. Các vạch của phổ hồng ngoại có nghĩa gì là chuyện của A2 và Q3, còn bản thân thiết bị thì ở A9. Trong tập này, Chương 8 rời các pic và theo nhiều phản ứng đi qua thời gian. Ở đó, một bước quá dài lại trở lại, với những tác hại khác.

## Cùng trao đổi

1. Hình vẽ một đường cong đã làm trơn trông đáng tin hơn hình có nhiễu. Tạp chí có nên đòi cả hai không?
2. Một thiết bị làm thay bạn mọi lựa chọn thì dễ dùng. Trong bốn lựa chọn, bạn muốn thấy cái nào trên màn hình, và cái nào giấu đi cũng được?
3. Hai phổ của cùng một mẫu khác nhau. Bạn tìm lí do theo thứ tự nào?
