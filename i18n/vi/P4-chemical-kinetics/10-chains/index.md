---
title: Dây chuyền
source: content/P4-chemical-kinetics/10-chains/index.md
source_hash: 26cf5040
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1907, hai nhà hoá học ở Leipzig in một bảng số nhỏ. Hydrogen và bromine cho hydrogen bromide, $\ce{H2 + Br2 -> 2HBr}$, trong bóng tối của một bể nóng. Họ cho phản ứng chạy năm lần. Lần nào cũng cùng một lượng hydrogen, cùng một lượng bromine và cùng một thời gian, 25 phút. Chỉ có một điều khác: từ lần chạy thứ ba, một ít hydrogen bromide đã có sẵn từ đầu. @fig:whl-opening cho thấy năm lần chạy ấy.

::: figure fig:whl-opening {fig=p4-10-opening-table-1907 width=1}
Năm lần chạy của năm 1907. Thanh trên của mỗi cặp là lượng sản phẩm đã cho vào lúc đầu. Thanh dưới là lượng mà phản ứng tạo ra trong 25 phút. Số liệu: [@bodenstein1907], Bảng 7.
:::

Hãy nhìn các thanh dưới trong @fig:whl-opening. Cho vào càng nhiều sản phẩm thì sản phẩm mới tạo ra càng ít. Ở lần chạy cuối, nó là 0,0806 thay cho 0,1194, tức là ít hơn một phần ba.

Thoạt nghe thì điều này bình thường. Có nhiều sản phẩm thì phản ứng chạy ngược lại, phải không? Nhưng phản ứng này không chạy ngược. Ở những nhiệt độ ấy, hydrogen và bromine phản ứng đến cùng, đến khi không còn bromine, và hai nhà hoá học đã kiểm tra điều đó. Vậy sản phẩm không nằm trên đường về. Nó cũng không nằm trên đường đi, vì phương trình chỉ tạo ra nó từ hydrogen và bromine.

*Nó không tham gia, vậy mà nó vẫn là một cái phanh.* Bằng cách nào?

Max Bodenstein và Samuel Lind đã tìm lí do mà không thấy. Họ thử xem sản phẩm có giữ lấy bromine không. Không. Họ thử xem một chất khí nặng bất kì có làm được như thế không. Không. Cuối cùng họ viết ra một điều phỏng đoán, và thành thật nói rằng nó đặt một câu đố vào chỗ của một câu đố khác [@bodenstein1907, trang 190]. Họ có một định luật, và nó khớp tốt với các con số của họ. Nhưng họ không biết các phân tử làm gì.

Câu trả lời đến sau đó mười hai năm. Đó là một cái bánh xe. Khi đã nhìn ra nó, bạn hiểu được vì sao dầu ăn hỏng muộn rồi lại hỏng nhanh. Bạn thấy một lượng rất nhỏ của một chất có thể giữ yên cả một bồn chứa bằng cách nào, và vì sao có những phản ứng một hồi lâu không làm gì rồi tăng vọt.

*Chương này để đọc và để tính.* Bromine gây bỏng da và làm hại phổi, còn hydrogen cháy trong không khí. Các con số năm 1907 là của những người được đào tạo, trong phòng thí nghiệm. Ở chỗ nào trong chương có một phản ứng tăng vọt, các chất ở đó là tự đặt ra, và trang sách cho một mô hình chứ không cho công thức pha chế.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một định luật tốc độ có một cái tổng ở dưới vạch phân số, và nói chất nào là cái phanh;
- gọi tên khởi đầu, vòng quay, kết thúc và phanh trong một danh sách các giai đoạn;
- suy ra định luật năm 1907 từ năm giai đoạn, và nói mỗi hằng số có nghĩa gì;
- tính xem một lần khởi đầu cho bao nhiêu vòng, và nói vì sao một cái đèn sáng gấp bốn lần không cho tốc độ gấp bốn lần;
- nói vì sao một lượng rất nhỏ của một chất có thể giữ yên một dây chuyền, và giữ được bao lâu;
- phân biệt một dây chuyền dừng ở một mức với một dây chuyền tăng vọt.

## Bạn đã sẵn sàng chưa?

1. Các nguyên tử chlorine biến methane thành chloromethane. Điều gì làm cho nó là một phản ứng dây chuyền?
2. Chất X được tạo ra với tốc độ không đổi, và bị dùng hết với tốc độ $k[\mathrm{X}]$. Ở nồng độ nào thì X thôi thay đổi?
3. Định luật tốc độ của một acid A có bậc một phần hai theo A. Bạn lấy lượng A gấp bốn. Phản ứng nhanh gấp bao nhiêu lần?

Đây là các câu trả lời. Ở câu 1, một nguyên tử chlorine bị dùng hết trong một giai đoạn rồi lại được tạo ra trong giai đoạn sau, nên hai giai đoạn ấy lặp lại (@def:rad-chain-reaction trong O1, Chương 12). Ở câu 2, nó thôi thay đổi khi phần đi bằng phần đến, tức là ở $[\mathrm{X}] = r_\mathrm{made}/k$, với $r_\mathrm{made}$ là tốc độ tạo ra. Đó là một *trạng thái dừng*, và Chương 6 kể chuyện của nó. Ở câu 3, nó nhanh gấp đôi, vì $4^{1/2} = 2$ (@def:fas-order trong P2). Nếu câu 1 là mới với bạn, hãy đọc @sec:rad-wheel trước. Nếu câu 2 khó, hãy nghĩ đến một bồn tắm có vòi đang mở và lỗ thoát đang mở: nước dâng lên cho đến khi chảy ra bằng chảy vào.

## Dự đoán

Một cái đèn khởi đầu một dây chuyền trong một chất khí, và bạn đo xem sản phẩm đến nhanh chừng nào. Bây giờ bạn lấy một cái đèn sáng gấp bốn lần. Phản ứng nhanh gấp hai, gấp bốn hay gấp mười sáu lần? Hãy viết ra một trong ba câu ấy cùng với lí do của bạn. @sec:turns-for-each-start có câu trả lời, và nó còn nói thêm một điều về *độ dài* của dây chuyền.
