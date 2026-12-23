---
title: Năm mũi tên đi lạc
source: content/F1-mathematics-for-chemists/08-vectors/06-arrows-that-go-wrong.md
source_hash: b49963f6
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Đại học Bang Iowa, 2031 sinh viên đã giải bảy bài toán về mũi tên trong tuần đầu của khoá vật lí [@nguyen2003]. Trong số những người bắt đầu nửa sau của khoá học có dùng giải tích, hơn một phần tư không cộng được hai mũi tên trong một mặt phẳng. Ở khoá không dùng giải tích thì con số ấy là hơn một nửa. Các sinh viên này đã học xong nửa khoá vật lí. Một bài kiểm tra sau này, dựa trên bài làm của 2067 sinh viên, có cả một danh sách các lỗi [@barniol2014]. Vậy nếu bạn mắc một trong các lỗi sau đây thì nhiều người khác đã mắc nó trước bạn. Năm khung này là của chúng tôi, không lấy từ các bài báo ấy. Hãy trả lời câu hỏi trong mỗi khung trước khi đọc tiếp.

::: misconception mis:vec-sum-of-lengths (Tổng không dài bằng cả hai cộng lại)
Một mũi tên dài 3 cm và một mũi tên khác dài 2 cm. Tổng của chúng dài bao nhiêu?

Bất kì số nào từ 1 cm đến 5 cm. Hai độ dài là chưa đủ, vì còn thiếu góc. Trong @fig:vec-sum-lengths, cùng hai mũi tên ấy cho 5,00; 4,36; 2,65 và 1,00 cm. Chỉ khi các mũi tên cùng hướng thì độ dài mới cộng với nhau. Trong nước, mũi tên của mỗi liên kết là 1,51 D, còn tổng là 1,85 D chứ không phải 3,02 D (@ex:vec-dipole). Carbon dioxide cũng có hai mũi tên, và tổng của chúng bằng không. Cách cộng chúng có trong @sec:vec-tip-to-tail.
:::

::: figure fig:vec-sum-lengths {fig=f1-08-sum-lengths width=1 interactive=sum-of-two}
Cùng hai mũi tên, dài 3 cm và 2 cm, với bốn góc khác nhau. Mũi tên màu lục là tổng.
:::

::: misconception mis:vec-must-touch (Các mũi tên không cần chạm nhau)
Trong 1,2-dichlorobenzene, một lưỡng cực liên kết nằm ở đỉnh của vòng, lưỡng cực kia nằm ở bên cạnh. Chúng không có điểm chung nào. Bạn có được phép cộng chúng không?

Được. Mũi tên là một hướng và một độ dài, và nó không có chỗ cố định (@def:vec-arrow). Hãy dời một mũi tên mà không quay nó, cho đến khi gốc của nó ở ngọn của mũi tên kia (@sec:vec-tip-to-tail). Tổng không phụ thuộc vào chỗ bạn đã vẽ chúng. Điều bạn *không* được làm là quay một mũi tên cho hình vẽ đẹp hơn.
:::

::: misconception mis:vec-dot-is-arrow (Tích vô hướng không phải là một mũi tên)
Một người bạn tính $\mathbf{a}\cdot\mathbf{b} = -0{,}23$ cho hai liên kết của nước. Bạn ấy hỏi: "Số âm, vậy nó chỉ về hướng nào?" Bạn trả lời thế nào?

Không về hướng nào cả. Nó là một con số. Dấu của nó cho bạn biết về góc: dương khi góc nhỏ hơn 90°, bằng không ở 90°, và âm khi góc lớn hơn. Tích *là* một mũi tên là tích có hướng, và dấu của nó cho biết nó đứng ở phía nào của mặt phẳng (@sec:planes-and-twists). Trước khi dùng một tích, hãy nói bạn muốn tích nào: một con số để tìm góc, hay một mũi tên thay cho mặt phẳng.
:::

::: misconception mis:vec-methane-cross (Chữ thập trên giấy là một cái bóng)
Bạn vẽ methane như một chữ thập: C ở giữa, và H ở trên, dưới, trái, phải. Các góc trong hình vẽ là 90°. Hình vẽ có sai không?

Hình vẽ đúng, còn cách đọc thì sai. Hãy đặt methane vào hình lập phương của nó và nhìn hình lập phương từ phía trước (@fig:vec-methane-shadow). Bốn H nằm ở bốn đỉnh của một hình vuông, và các liên kết là một chữ thập. Máy ảnh thấy đúng như thế. Nhưng hai H nằm phía trước trang giấy và hai H nằm phía sau, mà trang giấy không nói ra điều đó. Trong danh sách toạ độ, số thứ ba giữ điều này. Bỏ nó đi thì 109,47° thành 90°, hoặc thành 180° với hai H ở hai đỉnh đối diện. @sec:vec-four-sticks tính góc với đủ cả ba con số.
:::

::: figure fig:vec-methane-shadow {fig=f1-08-methane-shadow width=1}
Một phân tử methane và hai cách nhìn nó. Nhìn từ phía trước, các liên kết làm thành một chữ thập có các góc vuông. Hai H có viền màu lam ở gần bạn hơn.
:::

::: misconception mis:vec-numbers-travel (Không trộn được toạ độ của hai tệp)
Bạn có một tệp của nước và một tệp của ethanol, và bạn muốn biết khoảng cách giữa hai nguyên tử oxygen. Bạn lấy toạ độ trừ cho nhau. Bạn đã tìm ra điều gì?

Không có gì về hoá học cả. Mỗi tệp có điểm không của riêng nó và các hướng của riêng nó, như thể hai người đã đo trong hai căn phòng. Trong cùng một tệp, các hiệu có ý nghĩa, vì điểm không và các trục triệt tiêu đi. Giữa hai tệp thì không. Với phần của cạnh và ångström cũng thế, như trong @pit:vec-bare-numbers. Danh sách toạ độ nào cũng thuộc về một bộ trục, và nó chỉ có nghĩa ở đó (@sec:vec-from-places).
:::

Có một thói quen tránh được cả năm lỗi. Trước khi tính, hãy vẽ nhanh các mũi tên cùng với các trục của chúng. Rồi viết ra bạn nghĩ kết quả sẽ mang dấu gì, hoặc phải nằm giữa hai số nào.
