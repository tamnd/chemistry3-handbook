---
title: Ghi chú
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/notes.md
source_hash: 2d8a6007
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1920, Wilhelm Lenz ở Hamburg viết ra ý tưởng về những nam châm nhỏ chỉ có thể chỉ theo hai hướng. Ông giao cho học trò Ernst Ising câu hỏi: chỉ riêng các láng giềng có làm nên được một nam châm không? Ising đếm cái hàng và không thấy trật tự ở bất cứ nhiệt độ nào trên không. Rồi ông lập luận rằng không gian sẽ cư xử như cái hàng, và ở đó ông sai. Luận án của ông là năm 1924, bài báo là năm 1925. Về sau ông dạy vật lí ở Đại học Bradley tại Peoria (Hoa Kỳ), và mất năm 1998, một ngày sau sinh nhật thứ 98 [@acharyya2026; @deoliveira2025].
:::

::: note {for=history}
Sai lầm ấy đứng vững mười một năm. Năm 1936, Rudolf Peierls nhìn vào bờ của các hòn đảo và lập luận rằng tấm giữ được trật tự khi lạnh. Năm 1941, Hendrik Kramers và Gregory Wannier tìm ra vị trí của bước chuyển từ tấm bạn cặp của nó (@exr:nei-partner). Năm 1944, Lars Onsager tìm ra cái tổng đầy đủ của tấm khi không có trường bên ngoài. Công thức cho điểm trung bình, với số mũ 1/8, được loan báo năm 1949. Dương Chấn Ninh (Chen Ning Yang) công bố chứng minh đầu tiên năm 1952 [@baxter2011; @deoliveira2025].
:::

::: note {for=history}
Láng giềng trung bình cũng lâu đời như cái lưới. Năm 1934, Lawrence Bragg và Evan Williams dùng nó cho trật tự trong hợp kim, và năm 1935, Ralph Fowler dùng cùng phép đếm ấy cho một chất khí trên bề mặt [@deoliveira2025]. Vậy bốn câu chuyện của @fig:nei-four-stories do những người khác nhau kể, và mãi về sau người ta mới thấy chúng là một.
:::

::: note {for=history}
Quy tắc với con xúc xắc đến từ một báo cáo năm 1953. Các tác giả muốn tính áp suất của một chất lưu gồm những đĩa cứng, chứ không phải một nam châm [@metropolis1953]. F5 kể thêm về nó (@sec:rnd-metropolis).
:::

## Các con số của chúng tôi

Mọi phép đếm đều từ chương trình của chúng tôi, `data/P6/small-grids`. Nó đi qua từng cách một trong 65 536 cách của lưới 16 ô. Với các tấm lớn hơn, nó cộng dần từng ô, hoặc dùng công thức khép kín cho một tấm có cỡ hữu hạn. Trong các con số ấy không có may rủi. Chỉ ba hình lớn và các ván chơi là đến từ những số ngẫu nhiên, với số khởi đầu cố định.

Các khối lượng riêng của carbon dioxide lấy từ WebBook của NIST [@nistgas2026]. Chúng thuộc về một phương trình được khớp với các phép đo, và ở gần đỉnh, phương trình ấy kém chắc chắn hơn ở nơi khác.

Chưa có người nào chơi bài thực hành này. Thời gian một giờ là ước đoán từ số lần gieo: trong ván in sẵn, 226 ô cần đến con xúc xắc.

Thừa số bắt đầu của xoắn ốc, 1/1000, là một số tròn để làm ví dụ. Con số đo được, 0,003, là từ một phép khớp với những sợi mà phần lớn là alanine [@yeritsyan2022].

## Một câu hỏi còn bỏ ngỏ

Hãy chơi bài thực hành với một con xúc xắc nhiều mặt hơn, hoặc với một đồng xu. Lưới 16 ô không có bước chuyển dứt khoát, nhưng nhiệt dung của nó có một cái bướu ở gần 2,4. Bạn có *nhìn thấy* cái bướu ấy trên bàn của mình được không? Bạn cần độ phân tán của năng lượng chứ không chỉ trung bình của nó (Chương 12). Phải mất bao nhiêu lượt? Chúng tôi chưa tính điều đó.

## Chương này dẫn đến đâu

Các bề mặt có chất khí thật ở trên nằm trong P8. Hợp kim, và cách chúng tách ra, nằm trong I5. Những protein đổi hình dạng cả khối nằm trong B4. Vì sao số mũ ở gần đỉnh giống nhau với nhiều thứ đến thế là một câu chuyện của vật lí, trong Tập T4 của Physics 3.0.

## Các sách khác

Hai bài báo nhân sinh nhật thứ một trăm của mô hình này đọc miễn phí được, và có thể đọc phần lớn mà không cần nhiều toán. Mário de Oliveira kể ý tưởng ấy từ đâu đến [@deoliveira2025]. Muktish Acharyya và các tác giả khác kể cuộc đời Ernst Ising và liệt kê những gì người ta đã làm với mô hình của ông [@acharyya2026]. Bài tổng quan của Andrea Pelissetto và Ettore Vicari có các số mũ ở gần bước chuyển của nhiều chất lưu và nam châm [@pelissetto2002]. Bài này viết cho người trong nghề.

## Hãy trò chuyện

1. Trong một thành phố, người ta bắt đầu đeo khẩu trang, hoặc thôi đeo, một phần vì láng giềng của họ làm thế. Bạn dùng được điều gì trong chương này cho câu chuyện ấy, và nó sai ở chỗ nào? Con người có nhiệt độ không?
2. Chứng minh của Ising cho cái hàng là đúng, còn ước đoán của ông cho không gian là sai. Với giấy và bút chì, ông có thể tìm ra sai lầm bằng cách nào?
3. Láng giềng trung bình sai ở gần bước chuyển, vậy mà người ta vẫn dùng nó hằng ngày. Khi nào thì bạn dùng nó?

Và một việc để làm. Hãy ngắm một đàn chim, hoặc nghe cả khán phòng vỗ tay sau một buổi hoà nhạc. Khi nào thì tất cả bắt cùng một nhịp? Ở đó láng giềng là ai, và cái giá có thể là gì?
