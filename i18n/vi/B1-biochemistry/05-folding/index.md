---
title: Sự cuộn gấp
source: content/B1-biochemistry/05-folding/index.md
source_hash: bf88ba06
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đập một quả trứng vào cái chảo ấm. Chưa đầy hai phút sau, phần trong và lỏng đã thành trắng và chắc (@fig:fld-opening). Để chảo nguội. Lòng trắng vẫn trắng. Cho nó vào tủ lạnh, chờ một tuần, thêm nước: nó không bao giờ lỏng lại nữa.

Bây giờ hãy lấy một protein khác. *Ribonuclease* có trong tuyến tuỵ của bò. Suốt nhiều năm, người ta làm sạch nó theo một cách nghe như nấu ăn. Họ đun dung dịch của nó trong một acid yếu lên đến khoảng giữa 95 và 100 °C. Hầu hết các protein khác không qua nổi việc này. Ribonuclease thì qua được. Để ống nghiệm nguội đi, và protein vẫn trong suốt, vẫn tan, vẫn làm việc như trước [@klink2000].

::: figure fig:fld-opening {fig=b1-05-opening-egg-and-tube width=1}
Hai protein nóng lên rồi nguội đi. Lòng trắng trứng vẫn trắng. Ribonuclease trong ống nghiệm vẫn trong và lại làm việc được.
:::

Nhiệt đã làm gì với hai protein ấy? Các chuỗi không bị cắt. Bạn đã biết từ Chương 4 rằng trong nước một liên kết peptide bền hàng thế kỉ, và hai phút trong chảo không thay đổi được điều đó. Vậy trong cả hai trường hợp, thứ bị mất là *hình dạng*. Một trong hai protein đã lấy lại được hình của mình, mà trong ống nghiệm chẳng có ai giúp nó.

*Ai bảo cho chuỗi biết phải có hình nào?* Ở đó không có khuôn, không có dụng cụ, cũng không có tế bào. Chỉ có nước, một ít muối và chuỗi. Trong chương này bạn sẽ gặp một thí nghiệm hỏi đúng câu ấy. Rồi bạn làm các phép tính về nó: một protein chắc đến đâu, nó có thể có bao nhiêu hình, và vì sao nó không thử hết.

::: figure fig:fld-three-views {fig=b1-05-three-views-egg-white width=1}
Lòng trắng trứng theo ba cách nhìn. Một cái chảo mà ta nhìn thấy. Những chuỗi mở ra và bám lấy nhau. Tổng của hai năng lượng lớn gần như triệt tiêu nhau.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một protein mất gì khi nó mở ra, và giữ lại gì;
- kể thí nghiệm với ribonuclease cho thấy điều gì, và không cho thấy điều gì;
- tính phần số chuỗi đang mở từ một năng lượng, và đọc một đường cong nóng chảy;
- dùng một phép đếm để chỉ ra rằng không chuỗi nào tìm được hình của mình bằng cách thử hết mọi hình;
- đọc xem một chương trình máy tính chắc chắn đến đâu về hình mà nó đoán trước.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng có $\Delta H$ và $\Delta S$ đều âm. Lạnh giúp nó, hay nóng giúp nó?
2. Ở 25 °C, một phản ứng có $\Delta G^\circ = -5{,}7$ kJ/mol. Hằng số cân bằng của nó lớn khoảng bao nhiêu?
3. Vì sao các giọt dầu trong nước chảy lại với nhau?
4. Một cầu nối giữa hai cysteine giữ hai chỗ của chuỗi ở cạnh nhau. Nó có tìm ra hai chỗ ấy không?

Ở câu 1, đó là lạnh: nóng làm $T\,\Delta S$ lớn lên, và ở đây số hạng này chống lại phản ứng (@sec:why-gibbs-energy). Ở câu 2, đó là khoảng 10, và cứ thêm 5,7 kJ/mol thì được thêm một lần mười (@eq:far-gibbs-constant). Ở câu 3, khi các giọt chung một bề mặt thì ít nước phải xếp thành trật tự quanh dầu hơn. Đó là hiệu ứng kị nước của Chương 2. Ở câu 4 là không. Cầu nối giữ lại thứ đã tìm được chỗ của mình (@sec:pep-insulin). Ở đây câu thứ hai quan trọng nhất. Nếu nó khó, hãy đọc @sec:far-heat và trang đứng trước mục ấy trước đã.

## Dự đoán

Có người lấy một mol protein đã cuộn gấp, khoảng 14 kg, và mở từng chuỗi ra. Việc này tốn bao nhiêu năng lượng Gibbs ở 25 °C? Hãy chọn một: gần 40 kJ, gần 400 kJ hay gần 4000 kJ. Để so sánh: một mol liên kết C-C tốn khoảng 330 kJ. Hãy viết ra lựa chọn của bạn cùng một lí do. Câu trả lời ở @sec:a-small-balance.
