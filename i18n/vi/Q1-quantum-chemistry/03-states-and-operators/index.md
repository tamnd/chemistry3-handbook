---
title: Trạng thái và toán tử
source: content/Q1-quantum-chemistry/03-states-and-operators/index.md
source_hash: ced8eefd
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1989, Akira Tonomura và bốn đồng nghiệp công bố một đoạn phim [@tonomura1989]. Phim quay các electron đến một màn ảnh, mỗi lần một electron, và mỗi electron có hai lối để đi tới đó.

Một chấm sáng lên ở gần mép trái. Rồi một chấm ở giữa. Rồi một chấm tít bên phải. Bạn xem mười chấm, hai mươi, năm mươi, và chỉ thấy như bụi bám. Trong phòng không ai nói được chấm kế tiếp sẽ rơi vào đâu. Hãy đi ra ngoài, và trở lại khi đã có hàng nghìn chấm. Bây giờ màn có những vân sọc. Chiếu lại phim với những electron khác. Các chấm rơi vào những chỗ khác, còn các vân thì vẫn thế.

::: figure fig:ope-opening-dots-of-electrons {fig=q1-03-opening-dots-of-electrons width=1}
Cùng một màn ảnh sau 10, 200, 3000 và 50 000 electron. Các chấm này do một chương trình vẽ ra từ bình phương của một sóng ở sau hai khe. Chúng không phải là ảnh chụp của thí nghiệm.
:::

Trong P1, bạn đã thấy một lần chạy với 6235 electron (@fig:orb-one-dot-at-a-time). Ở đó, có được các vân là ta hài lòng. Bây giờ hãy nhìn lại các chấm. Đồng xu cũng xử sự như vậy: không ai biết lần tung kế tiếp ra gì, mà ai cũng biết mỗi mặt ra chừng bao nhiêu lần sau mười nghìn lần tung. Nhưng đồng xu có hai mặt, và bạn xem được chúng trước khi tung. Còn electron, trước khi có cái chấm của mình, nó có gì?

Chương này nói chính xác lí thuyết biết gì trước chấm đầu tiên, và không biết gì. Trong chương có ít chất và nhiều phép tính nhỏ. Bạn đã giải cái hộp ở Chương 2, nên trong tay bạn có sẵn một bộ hàm sóng để hỏi. Trung bình thì electron ở đâu? Nó nhanh đến đâu? Trong femtô giây tới, đám mây sẽ ra sao? Với mỗi câu hỏi, trước tiên ta tính bằng tay một trường hợp. Rồi ta nhìn lại việc mình vừa làm, và chỉ đến lúc ấy nó mới thành quy tắc. Ở cuối chương có sáu quy tắc trên một trang, và phần còn lại của tập này không cần thêm quy tắc nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- lấy trung bình và độ trải từ một hàm sóng, và phân biệt trung bình với vị trí hay gặp nhất;
- nói một toán tử làm gì, và thử xem một hàm có phải là hàm riêng của nó không;
- nói vì sao một sóng chạy cần đến số phức;
- nói khi nào một trạng thái đứng yên, khi nào đám mây của nó chuyển động, và một lượt đung đưa mất bao lâu;
- tách một trạng thái thành các phần, và nói xác suất của mỗi năng lượng;
- nói hai đại lượng nào không thể cùng xác định, và vì sao dụng cụ tốt hơn cũng không giúp được.

## Bạn đã sẵn sàng chưa?

1. Ma trận có các hàng $(2; 1)$ và $(1; 2)$ tác dụng lên mũi tên $(1; 1)$. Kết quả là gì, và nó có gì đặc biệt?
2. Số phức $\cos 40° + \mathrm{i}\sin 40°$ có độ dài bao nhiêu?
3. Mười lần gieo xúc xắc cho 1, 1, 2, 3, 3, 4, 5, 5, 6 và 6. Trung bình là bao nhiêu? Có lần gieo nào ra số ấy không?
4. Hàm sóng của mức 2 trong hộp 1 nm là hàm nào, và nút của nó ở đâu?

Đây là câu trả lời. Ở câu 1, đó là $(3; 3)$. Mũi tên chỉ dài ra gấp ba, nên nó là một vectơ riêng có giá trị riêng 3 (@def:eig-value trong F1). Ở câu 2, độ dài là 1, với góc nào cũng thế (@der:wav-euler trong F1). Ở câu 3, trung bình là 3,6, và không con xúc xắc nào ra được số ấy. Ở câu 4, đó là $\sqrt 2\,\sin 2\pi x$, với $x$ tính bằng nanômét, và nút ở chính giữa, tại 0,5 nm (@eq:box-height). Nếu câu 1 hay câu 2 khó với bạn, trước hết hãy mở F1 ở @sec:eig-shadows hoặc @sec:wav-which-way. F1 đã làm gì với các mũi tên thì chương này làm như thế với các hàm số.

## Dự đoán

Một electron ở mức 2 của một cái hộp. Bạn chuẩn bị 1000 cái hộp như thế, và nhìn vào mỗi hộp một lần xem electron ở đâu. Bạn tìm được vị trí trung bình nào? Trong 1000 electron, có bao nhiêu electron nằm gần vị trí trung bình ấy, cách nó không quá một phần hai mươi chiều dài hộp về mỗi bên? Hãy viết ra hai con số. @sec:ope-average-of-nowhere sẽ trở lại với chúng.
