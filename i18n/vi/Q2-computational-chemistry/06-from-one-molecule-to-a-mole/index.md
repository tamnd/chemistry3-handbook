---
title: Từ một phân tử đến một mol
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/index.md
source_hash: "de589612"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ens-opening {fig=q2-06-opening-one-row-is-wrong width=1}
Sáu chất khí cùng số sóng của chúng. Cột thứ ba có các entropy lấy từ những phép cộng của chương này, làm từ khối lượng, hằng số quay và các dải đo được [@cccbdb2022; @huberherzberg2026]. Cột cuối có giá trị của các bảng số [@cox1989; @cccbdb2022].
:::

Một công thức cho cả sáu chất khí, và không ai chọn hay nắn con số nào để cho nó khớp. Hãy đi xuống theo hai cột. Ở năm hàng, chúng khác nhau nhiều nhất là 0,12. Ở một hàng thì chúng không hợp nhau đến thế. Hàng ấy lệch 0,75, gấp sáu lần. Hãy tìm ra hàng đó trước khi đọc tiếp.

Phân tử này có gì khác? Câu trả lời sẽ không phải là "có người làm sai". Phép cộng đã làm đúng việc nó vẫn làm. Câu hỏi là *chúng ta* đã đưa gì vào đó. Với ethane thì tác hại nhỏ. Ở một phân tử lớn hơn, cũng điều ấy có thể làm hỏng một kết quả, và một chương trình làm đúng những phép cộng này.

Chương này leo từ một phân tử lên một mol. Đến lúc này, bạn có một năng lượng, một cấu trúc và, nhờ Chương 4, bằng chứng rằng cấu trúc ấy là một cực tiểu. Nhà hoá học muốn nhiều hơn: một lượng nhiệt, một entropy, một hằng số cân bằng. Tất cả đều đến từ một danh sách ngắn các con số ở cuối kết quả in ra, qua những phép cộng viết vừa một tấm bưu thiếp. Tập P6 đã cho thấy vì sao các phép cộng ấy đúng. Ở đây, bạn học cách dùng chúng với các con số của một kết quả in ra, nhìn ra con số làm hỏng một kết quả, và nói được phần còn lại đáng tin đến đâu. (Các lần chạy của chúng tôi cho chương này chưa xong. @rem:ens-to-come nói những gì sẽ đến từ đó và đến ở chỗ nào.)

::: figure fig:ens-three-views {fig=q2-06-three-views-nitrogen width=1}
Nitơ qua ba góc nhìn: không khí trong một cái bình, các phân tử đang bay, quay và dao động, và ba con số mang toàn bộ entropy. Các phân tử được vẽ to quá nhiều và gần nhau quá nhiều.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nêu tên bốn bậc từ $E$ đến $G$ và tìm thấy chúng trong kết quả in ra của một chương trình;
- tính entropy của một chất khí nhỏ từ một khối lượng, các hằng số quay và một danh sách sóng, bằng máy tính bỏ túi;
- nói được vì sao một sóng điều hoà tính ra lại nằm trên dải đo được, và chia khoảng chênh ấy làm hai;
- tính một hằng số cân bằng, so nó với hằng số trong bảng, và nhìn độ lệch mà biết năng lượng sai hay entropy sai;
- tìm ra cái sóng làm hỏng một kết quả, sửa nó, và nêu tên cách sửa trong một báo cáo;
- đổi $\Delta G$ từ 1 bar sang 1 mol/L với đúng dấu.

## Bạn đã sẵn sàng chưa?

1. Một chất khí có hai trạng thái với các năng lượng 0 và $kT$. Tổng thống kê của nó lớn bao nhiêu?
2. Một phân tử methane, $\ce{CH4}$, có bao nhiêu dao động?
3. Với một phản ứng, $\Delta G^\circ = \qty{-5.7}{kJ/mol}$ ở 298 K. Hằng số của nó gần 0,1, gần 1 hay gần 10?

Đáp án như sau. Câu 1: $1 + \mathrm e^{-1} = 1{,}37$. Câu 2: $3\times5 - 6 = 9$. Câu 3: 10, vì $\mathrm e^{5{,}7/2{,}479} = 10$. Nếu hai trong ba câu đến ngay trong đầu, hãy đi tiếp. Nếu không, hãy đọc các ô dưới đây.

> **Tổng thống kê.** Mỗi mức được tính với $\mathrm e^{-E/kT}$, và tổng của những con số này nói có bao nhiêu mức đang mở. Entropy đến từ tổng ấy và từ năng lượng trung bình (@eq:prt-entropy).

> **Dao động.** $N$ nguyên tử chuyển động theo $3N$ cách. Ba cách là cả phân tử bay, ba cách là cả phân tử quay, còn với một hàng nguyên tử thẳng thì chỉ có hai cách quay. Phần còn lại là dao động (@law:nmd-count).

> **Hằng số và năng lượng Gibbs.** $\Delta G^\circ = -RT\ln K$. Ở nhiệt độ phòng, một thừa số mười trong hằng số tốn 5,7 kJ/mol. Tập P6 tìm hằng số từ các mức (@eq:keq-ratio).

## Dự đoán

Nitơ, $\ce{N2}$, ở 298 K. Ba chuyển động làm nên entropy của nó. Chuyển động nào cho phần lớn nhất?

- nó bay qua cái bình
- nó quay quanh chính nó
- liên kết của nó dao động

Hãy viết câu trả lời ra, cùng một phỏng đoán về phần của nó, tính bằng phần trăm. @sec:ens-three-sums có lời giải.

## Đường đi của chương

@sec:ens-one-number leo cầu thang từ $E$ đến $G$. @sec:ens-curvature nhìn vào các sóng, thứ mà tất cả dựa vào. @sec:ens-three-sums làm các phép cộng bằng tay. @sec:ens-four-gases tính một hằng số từ bốn phân tử và một lượng nhiệt, rồi mới mở sách. @sec:ens-soft tìm ra hàng lạ trong hình đầu tiên. @sec:ens-two-rooms kết thúc bằng một logarit mà nhiều bài báo viết sai. Sau đó là hai bài thực hành, một bài với máy tính bỏ túi và một bài với sáu chất khí.
