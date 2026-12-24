---
title: Những phân tử ngẫu nhiên
source: content/F5-programming-and-data-for-chemists/10-random-molecules/index.md
source_hash: ad64553d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rnd-opening {fig=f5-10-opening-twenty-cells width=1}
Hai mươi tế bào, mỗi hàng một tế bào. Lúc đầu mỗi tế bào có 30 bản sao của một phân tử, và đã một chu kì bán huỷ trôi qua. Chấm tô kín là một bản còn lại. Con số ở cuối hàng đếm các chấm ấy. Tính bằng chương trình ở @sec:rnd-many-cells.
:::

Một tế bào viết một mẩu tin ngắn lên một phân tử, đọc nó vài lần rồi để nó rã ra. Sau đó tế bào viết mẩu tin tiếp theo. Một mẩu tin như thế thường chỉ có vài bản. Ở vi khuẩn *E. coli*, một nhóm nghiên cứu đã đếm các mẩu tin của 137 gen. Các số trung bình nằm từ một bản trong hai mươi tế bào đến năm bản trong mỗi tế bào [@taniguchi2010].

Hãy lấy một tế bào giàu hơn chút ít. Nó có 30 bản của một mẩu tin, nó vừa ngừng viết mẩu tin ấy, và chu kì bán huỷ là 10 phút. Tế bào này do chúng tôi bịa ra, nhưng các con số của nó không lạ. Ở nấm men, người ta thấy mẩu tin của một gen có 4 hoặc 5 bản hoàn chỉnh trong một tế bào, và chu kì bán huỷ chừng 13 phút [@trcek2018].

Bạn đợi mười phút rồi đếm. Định luật phân rã nói rằng một nửa số bản đã mất, vậy còn lại 15. Giờ hãy nhìn @fig:rnd-opening. Ở đó có hai mươi tế bào như thế. Tế bào thứ nhất có 15 bản. Tế bào thứ hai có 16, thứ ba 10, thứ tư 19. Bao nhiêu lần thì được 15, như định luật nói? Ở ba hàng trong hai mươi hàng.

Vậy định luật sai chăng? Không. Nhưng nó không nói điều mà có lẽ bạn đã đọc ra từ nó.

::: figure fig:rnd-three-views {fig=f5-10-three-views-thirty width=1}
Một tế bào nhìn theo ba cách. Người ta nhìn thấy một tế bào. Bên trong có 30 bản sao, và mỗi bản hoặc còn nguyên, hoặc đã mất. Đường cong của định luật chạy trơn tru, còn số đếm thì đi xuống theo bậc thang.
:::

Máy tính chơi được trò này bao nhiêu lần tuỳ bạn. Để chơi, nó cần sự ngẫu nhiên, mà máy tính lại là cái máy cuối cùng người ta nghĩ đến khi đi tìm ngẫu nhiên: nó làm đúng điều chương trình bảo, lần nào cũng thế. Trong chương này bạn sẽ thấy một quy tắc dài một dòng làm ra những con số trông như may rủi. Với những con số ấy, bạn theo dõi 30 phân tử theo hai cách, bạn học cách biết một câu trả lời dựa vào may rủi đáng tin đến đâu, và cuối cùng một phân tử tự tìm ra định luật Boltzmann bằng cách loạng choạng lên xuống giữa hai mức. Bước nào cũng làm bằng bút chì trước. Không có máy tính bạn vẫn theo được, vì kết quả in ra nào cũng có sẵn trên trang.

## Mục tiêu

Sau chương này bạn có thể:

- làm ra một dãy số từ một quy tắc, và nói trong đó cái gì là ngẫu nhiên, cái gì không;
- theo dõi 30 bản sao của một phân tử bằng những bước ngắn, và cả bằng cách đi từ sự kiện này đến sự kiện kế tiếp;
- nói một số đếm được phép lệch khỏi định luật trơn tru bao xa trước khi bạn phải thấy lạ;
- đưa ra câu trả lời của các lần thử ngẫu nhiên kèm theo độ xê dịch của nó, và nói cần bao nhiêu lần thử để có câu trả lời tốt hơn;
- để một chuyến đi ngẫu nhiên tìm ra các phân tử chia nhau hai mức ra sao, mà không cần công thức cho các phần ấy.

## Bạn đã sẵn sàng chưa?

1. Một chất có chu kì bán huỷ 10 phút. Sau 30 phút còn lại bao nhiêu?
2. Hằng số tốc độ của một phân rã bậc một là $k = \qty{0.0693}{min^{-1}}$. Chu kì bán huỷ của nó là bao nhiêu?
3. Bạn tung 30 đồng xu. Bạn dự đoán được bao nhiêu mặt ngửa, và thường thì bạn sẽ lệch khỏi số đó chừng bao nhiêu?
4. Chia 38 cho 16 thì số dư là bao nhiêu?

Đây là các đáp án. Câu 1: một phần tám, vì ba chu kì bán huỷ đã trôi qua (@def:fas-half-life). Câu 2: $\ln 2/k = \qty{10.0}{min}$ (@der:fas-first-order). Câu 3: bạn dự đoán 15, và độ phân tán là $\sqrt{30 \times 0{,}5 \times 0{,}5} = 2{,}7$ (@der:cha-spread). Câu 4: 6, vì $38 = 2 \times 16 + 6$. Nếu đáp án thứ ba còn mới với bạn thì không sao. Bạn sẽ gặp lại nó với ba mươi phân tử thay cho các đồng xu.

## Dự đoán

Có người tung một đồng xu 30 lần và ghi lại sấp hay ngửa. Khả năng để ở đâu đó trong dãy có ít nhất năm mặt giống nhau đi liền nhau là bao nhiêu? Hãy chọn một: khoảng 5 phần trăm, khoảng 20 phần trăm, khoảng 60 phần trăm. Hãy viết dự đoán của bạn ra. Bạn sẽ gặp câu trả lời ở @sec:rnd-three-rows.
