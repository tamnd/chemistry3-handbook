---
title: Ghi chú
source: content/F1-mathematics-for-chemists/11-counting-and-chance/notes.md
source_hash: 8db9b856
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

Năm 1910, Rutherford và Geiger in bảng 2608 khoảng của họ, và phía sau bảng là một ghi chú toán học của H. Bateman [@rutherford1910]. Ông đã tính cho họ xem ngẫu nhiên sẽ cho những con số nào. Định luật mà ông tìm được chính là định luật ở @eq:cha-poisson. Các tác giả không đi tìm một định luật toán học. Họ muốn biết các nguyên tử của một nguồn có phân rã từng cái một, mỗi cái tự nó hay không. Một chớp sáng không nói được điều đó, nên họ đếm mười nghìn. Căn ở @eq:cha-root khi ấy đã được biết. Theo lời kể của họ, năm 1905 E. von Schweidler đã chỉ ra rằng một số đếm như thế lệch bằng căn của trung bình của nó.

Định luật mang tên Poisson chứ không mang tên Bateman, vậy nó phải cũ hơn. Chúng tôi không mở nguồn nào về lịch sử ban đầu của định luật, nên không kể ở đây.

Mạch kia của chương, từ việc đếm số cách đến năng lượng của các phân tử, bắt nguồn từ Ludwig Boltzmann năm 1877. Bài báo của ông có bản tiếng Anh kèm lời bình [@sharp2015]. P2 nói về chỗ của nó trong lịch sử của entropy (@sec:why-note-clausius).

## Một câu hỏi còn để ngỏ

Chúng tôi không tìm thấy phép đếm nào về các ion tự do của một tế bào. Chúng tôi lấy một pH đo trên nhiều tế bào [@martinez2012] và một thể tích đo trên những tế bào khác [@volkmer2011], rồi nhân với nhau. Sau đó mô hình @mod:cha-cell cho độ phân tán. Trong ba giả thiết của nó, bạn sẽ thử giả thiết nào trước, và bạn phải thấy gì? Không thể chụp ảnh các ion trong một thể tích nhỏ. Nhưng một enzyme làm việc nhanh hơn ở nơi có tính acid sẽ đổi tốc độ khi các ion đến rồi đi. Nó phải nhanh đến đâu?

## Đi tiếp về đâu

F3 dùng hình chuông cho độ phân tán của các lần đọc, và nó bắt đầu ở nơi chương này kết thúc (@sec:sca-more-causes). Trong P1, tốc độ của các phân tử khí là một đám đông nữa chia nhau năng lượng của mình. Tập P6 trong kế hoạch, về nhiệt động lực học thống kê, bắt đầu từ những đồng xu và định luật Boltzmann. Và mỗi phổ khối lượng trong các tập hoá hữu cơ có những vạch như các vạch của $\ce{CBr4}$, nên mẹo với M+1 sẽ trở lại ở đó.

## Những cuốn sách khác

Việc đếm số cách là một phần của toán học, có tên là *tổ hợp*, và phần còn lại của chương thuộc về lí thuyết xác suất. Các chứng minh thuộc về Math 3.0, chẳng hạn rằng các bình phương của những độ phân tán độc lập cộng lại với nhau, và rằng tổng của nhiều bước đi đến một hình chuông. Chúng tôi dùng các kết quả ấy và thử chúng trên đồng xu. Nếu muốn tự đi tiếp, bạn hãy viết một chương trình tung 20 đồng xu mười nghìn lần. Nó chỉ cần mười dòng, và nó trả lời những câu hỏi mà không công thức nào trong chương này trả lời.

## Cùng nhau bàn luận

1. Một tờ báo viết rằng ở một ngôi làng nhỏ, số ca của một bệnh hiếm đã tăng gấp đôi trong một năm, từ hai ca lên bốn ca. Bạn hỏi gì trước khi đi tìm nguyên nhân?
2. "Mỗi phân tử chuyển động ngẫu nhiên, nên không thể nói gì về khối khí." Bạn sẽ đổi chữ nào trong câu này?
3. Trong một lớp, mỗi người trong 30 học sinh tung một đồng xu năm lần. Bao nhiêu người sẽ được năm kết quả giống nhau? Có ai trong số họ có năng khiếu không?

Và một thứ để cho xem. Hãy nhờ một người bạn viết ra một dãy 50 lần tung đồng xu, chỉ bằng cách nghĩ ra trong đầu. Rồi tung một đồng xu 50 lần và ghi lại dãy thật. Tìm chuỗi dài nhất gồm những kết quả giống nhau trong cả hai dãy. Dãy bịa gần như bao giờ cũng chỉ có những chuỗi ngắn, vì người bịa thấy năm mặt ngửa liên tiếp trông "sai". Trong 50 lần tung thật, khoảng bốn trong năm dãy có một chuỗi năm kết quả hay dài hơn.
