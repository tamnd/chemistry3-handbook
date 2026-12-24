---
title: Nung nóng hay ép lại?
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/index.md
source_hash: be180b05
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sqz-opening-one-line {fig=p3-13-opening-one-line-of-1923 width=1}
Một hàng của một bảng số năm 1923: phần ammonia trong khối khí đã đứng ở 450 °C cho đến khi không còn gì thay đổi [@larson1923].
:::

Năm 1923, Alfred Larson và R. L. Dodge cho nitơ và hydrogen chảy chậm qua một chất xúc tác nóng trong một cái ống bằng sắt. Ống ở 450 °C, và khí bên trong ép với áp suất 100 atmôtphe. Ở phía sau ống, họ đo xem bao nhiêu phần khí đã thành ammonia. Họ tìm được 16,35 phần trăm. @fig:sqz-opening-one-line có cả hàng ứng với nhiệt độ này.

Bây giờ mời bạn ngồi vào bàn. Bạn có một bảng ghi nhiệt và entropy của ba chất khí. Bạn có mười hai chương vừa qua. Bạn không có ống, không có chất xúc tác, không có máy nén. Bạn có tìm ra được 16,35 phần trăm không?

Bảng số không biết gì về cái ống. Các con số của nó đến từ việc đốt khí trong nhiệt lượng kế, từ việc làm ấm khí, và từ ánh sáng mà khí thu vào. Những người lập bảng có xem đến những cái ống như thế này, bạn sẽ thấy, nhưng họ giữ lại con số của nhiệt lượng kế. Nếu con số vẫn ra như nhau thì nhiệt, entropy và áp suất là các bộ phận của cùng một cỗ máy, và ta đã hiểu cỗ máy ấy. @fig:sqz-three-views cho thấy cỗ máy làm việc với cái gì.

Con số sẽ ra. Ta sẽ được 16,2, và có thể dừng ở đó mà tự hào. Nhưng ta đi tiếp, làm cho lí thuyết tốt hơn, và câu trả lời lại *kém đi*. Chương này kể về con đường đến 16,2, và về lí do khiến câu trả lời tốt hơn lại nằm xa hơn. Cuối cùng, chính lượng ammonia của năm 1923 sẽ nói cho ta biết điều gì đó về một lượng nhiệt đo bằng nhiệt lượng kế.

::: figure fig:sqz-three-views {fig=p3-13-three-views-press width=1}
Phản ứng dưới ba góc nhìn. Nhìn lớp thép thì chẳng thấy gì. Ở bên trong, bốn phân tử trở thành hai rồi trở lại. Viết bằng kí hiệu: hỗn hợp có đúng thương số bằng $K$.
:::

Hydrogen ở 100 atmôtphe trong một cái ống nóng là việc của một phòng thí nghiệm được xây riêng cho nó. Các nhà máy của @lab:sqz-ten-factories và cái ống của @lab:sqz-ammonia-1923 chỉ nằm trên giấy, và mọi việc khác bạn làm trong chương này cũng vậy.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $K$ ở nhiệt độ bất kì từ một bảng cho 25 °C cùng các nhiệt dung, và nói coi $\Delta H$ là không đổi thì phải trả giá bao nhiêu;
- nói áp suất làm thay đổi gì trong một hỗn hợp, và để yên cái gì;
- đoán trước một chất khí không phản ứng sẽ gây ra điều gì ở thể tích không đổi và ở áp suất không đổi, không cần mẹo nhớ nào;
- tính lượng ammonia trong một hỗn hợp, với khí lí tưởng và với khí thực;
- nói câu trả lời như thế chắc chắn đến đâu, và dùng một hỗn hợp đã đo để kiểm tra một lượng nhiệt.

## Bạn đã sẵn sàng chưa?

1. $\Delta G^\circ$ của một phản ứng là $\qty{-32.73}{kJ/mol}$ ở 25 °C, và ở đó $RT = \qty{2.479}{kJ/mol}$. $\ln K$ bằng bao nhiêu? Quy tắc nằm ở Chương 12 (@eq:ext-rule).
2. Phản ứng tạo ammonia toả 91,8 kJ/mol ở 25 °C. $\Delta C_p$ của nó âm. Ở 450 °C nó toả nhiều nhiệt hơn hay ít hơn? Chương 3 có diện tích cần dùng (@eq:tab-kirchhoff-area).
3. Trong một hỗn hợp, một chất khí có phần mol 0,16, và áp suất chung là 100 bar. $\phi$ của nó là 0,99. Áp suất riêng phần và hoạt áp của nó là bao nhiêu? Nếu cần, hãy xem lại @sec:fug-pairs.
4. Một mol $\ce{N2}$ và ba mol $\ce{H2}$ đã tạo ra nửa mol $\ce{NH3}$. Khi đó độ tiến triển $\xi$ và lượng của ba chất khí là bao nhiêu?

Các câu trả lời là: 13,20; nhiều hơn, 105,7 kJ/mol; 16 bar và 15,8 bar; 0,25 mol, cùng với 0,75 mol $\ce{N2}$, 2,25 mol $\ce{H2}$ và 0,5 mol $\ce{NH3}$.

## Dự đoán

Một bình thép chứa nitơ, hydrogen và ammonia đang cân bằng ở 450 °C. Ai đó ép argon vào bình, và áp kế đi từ 100 lên 129 atmôtphe. Thể tích của bình giữ nguyên, nhiệt độ cũng vậy. Argon không phản ứng với gì cả. Lượng ammonia sẽ ra sao? Hãy chọn trước khi đọc tiếp, và viết ra vì sao.

- **A.** Nó tăng. Áp suất cao hơn, mà áp suất thì giúp ammonia.
- **B.** Nó giảm. Argon chen vào giữa.
- **C.** Nó giữ nguyên.

@sec:sqz-argon có câu trả lời.
