---
title: Ghi chú
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/notes.md
source_hash: 41a84e96
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Nước có 998 kg/m³ và 1,0 mPa s, si-rô 1286 kg/m³ và 58,5 mPa s, còn không khí 1,2 kg/m³ và 0,018 mPa s, tất cả ở 20 °C. Cả tập này tính với những số ấy. Độ nhớt của nước lấy từ một phương trình khớp với rất nhiều số đo [@iapws2011]. Si-rô được đo ở cùng một phòng thí nghiệm vào hai thời kì, với 56,5 và 58,9 mPa s [@binghamjackson1918; @nbs440]. Chúng tôi lấy một giá trị ở giữa. Chúng tôi đọc cả hai bảng trong lớp chữ của một bản quét, và chưa có người thứ hai nào so lại bản chép của chúng tôi.

Cái thang từ không khí đến hắc ín lấy từ một bài viết phổ thông gom các số đo lại [@wikipediaviscosities2026]. Ở đó các con số cho đồ ăn trải rất rộng, và hũ trong bếp nhà bạn có thể nằm ngoài.

Đây là những số tròn của riêng chúng tôi: khối lượng riêng của cát, bụi, chất béo và sữa, độ nhớt của chất lỏng ở giữa các giọt béo, loại sơn và hai đoàn tàu. Các điểm của tương cà và các khối lượng của hai bạn học sinh là bịa ra. Bốn đường cong ở @fig:vsc-four-curves cũng thế.

Bảng hai cái ống ở bài tập cuối là do tính ra. Phần chảy êm của nó là định luật Hagen và Poiseuille. Cho phần chảy rối, chúng tôi dùng $f = 0{,}316\,\mathrm{Re}^{-1/4}$ cho ma sát trong ống trơn. Chương 6 nói $f$ là gì.

## Những gì chúng tôi chưa mở

Stokes năm 1851, Hagen năm 1839, Poiseuille năm 1840 và 1846, Reynolds năm 1883 và Bingham năm 1916 được kể theo các bài viết phổ thông. Công thức khớp của Schiller và Naumann có trong một bài báo về các viên bi tinh bột mà chúng tôi đã đọc phần phương trình [@argatov2023]. Chúng tôi chưa mở công trình của hai ông. Một bài kiểm tra với các câu hỏi về dòng chảy thì chúng tôi chỉ biết tên [@martin2003]. Không câu nào dựa vào nó.

Phần suy ra cái màng chảy hết là cho một cái màng dài và mỏng. Gần mép dưới có một viền giọt treo lại, và ở đó bề mặt chất lỏng giữ nó. Công thức không biết gì về điều ấy.

## Đôi lời về từ ngữ

::: note {for=teachers}
Định luật Newton có hai cách viết dấu. Chúng tôi viết mật độ dòng động lượng, có dấu trừ, vì tập này có ba định luật cùng một dạng. Sách cơ học viết ứng suất lên một mặt, không có dấu trừ. Các con số như nhau. Hãy để cả lớp dùng một cách và nói rõ là cách nào.

Trong tập này, kí hiệu của ứng suất cắt luôn có chỉ số s, vì ở các chương sau, $\tau$ đứng một mình sẽ là một thời gian. Trong lời nói hằng ngày, chữ "đặc" có hai nghĩa, và quan niệm sai thứ nhất của chương này sống nhờ vào đó. Có thể cấm chữ ấy trong một tiết học, và nói "nặng hơn trên mỗi lít" hoặc "nhớt" thay vào.

Bốn bậc của cái ống thường được học thuộc như một sự kiện. Hãy hỏi chúng từ đâu ra, cho đến khi cả lớp nói được "hai bậc do diện tích và hai bậc do tốc độ". Khi ấy bậc ba của khe phẳng chẳng còn làm ai ngạc nhiên.
:::

## Chương này dẫn đến đâu

Chương 3 có định luật thứ ba cùng dạng, cho nhiệt. Nó điền vào ô trống cuối cùng trên tấm thẻ. Cái màng trở lại ở đó và ở Chương 4, khi có thứ gì đó ngưng tụ hoặc khô đi trên nó. Chương 5 là nhà của số Reynolds. Chương 6 nói về dòng chảy rối, ống dài và bơm, và về những hạt nằm sát nhau đến mức chất lỏng phải tìm đường đi giữa chúng. Chương 11 đặt hạt vào một cái máy quay. Tập P4 dùng định luật Stokes để nối kích thước của phân tử với sự khuếch tán của nó (@eq:cro-stokes-einstein). Tập M1 có những mạch dài làm cho chất lỏng không nghe lời.

## Các sách khác

Phần lớn các sách về quá trình truyền bắt đầu bằng chương này, và viết các định luật cho cả ba hướng cùng một lúc. Chúng tôi giữ một hướng và một lát mỏng. Nếu bạn đọc tiếp một cuốn như thế, hãy tìm bốn dòng của cân bằng trong các phương trình dài của nó. Cả bốn đều có ở đó.

## Hãy trò chuyện

1. Trong phòng tắm, thứ nào cần một chất lỏng có ứng suất khởi đầu, và thứ nào không được có? Hãy lấy xà phòng, kem đánh răng, dầu gội và kem bôi tay.
2. Một thị trấn muốn có lượng nước gấp đôi qua đường ống cũ. Có thể thay đổi những gì, và mỗi cách tốn gì?
3. Giọt mưa, giọt sương mù và hạt mưa đá đều là nước. Vì sao chúng rơi xuống khác nhau đến thế?

Và một việc để cho người khác xem. Hãy bày @lab:vsc-draining-sheet, cùng với hộp an toàn của nó. Khi khối lượng sau một phút đã ghi trên bảng, hãy để mỗi người viết ra số đoán của mình cho khối lượng sau bốn phút.
