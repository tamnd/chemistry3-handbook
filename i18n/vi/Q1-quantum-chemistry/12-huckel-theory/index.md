---
title: Lí thuyết Hückel
source: content/Q1-quantum-chemistry/12-huckel-theory/index.md
source_hash: 64bef067
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:huc-opening {fig=q1-12-opening-ring-and-ring width=1}
Hai vòng nguyên tử carbon, mỗi góc có một nguyên tử hydrogen. Chất bên trái là một chất lỏng để được nhiều năm. Chất bên phải thì người ta chỉ nhìn thấy khi nó bị nhốt trong một cái lồng bằng khí đông lạnh.
:::

Hãy lấy sáu nguyên tử carbon (cacbon), cho mỗi nguyên tử một nguyên tử hydrogen (hiđro), rồi khép chúng thành một vòng. Bạn có benzene (benzen). Nó để được nhiều năm trong chai.

Bây giờ hãy làm y như thế với bốn nguyên tử. Trên giấy, vòng này trông cũng ổn như vòng kia: nguyên tử nào cũng có đủ bốn liên kết, và liên kết đơn với liên kết đôi thay phiên nhau. Nhưng phân tử này, cyclobutadiene, chỉ nhìn thấy được ở dưới khoảng 35 K, tức 35 độ trên độ không tuyệt đối, khi mỗi phân tử nằm một mình trong một khối khí đông lạnh [@wikipediacyclobutadiene2026]. Nếu chỉ có một phân tử thì nó sẽ tồn tại lâu. Hai phân tử vừa gặp nhau là chúng phản ứng với nhau ngay. Một hình vuông và một hình lục giác: thêm hay bớt một cặp cạnh thì làm được gì?

Lỗi không nằm ở cái góc. Có nhiều chai đựng những vòng bốn góc chỉ gồm liên kết đơn. Chuyện này liên quan đến các electron ở phía trên và phía dưới vòng: sáu electron trong phân tử này và bốn trong phân tử kia. **Vì sao sáu thì tốt, còn bốn thì xấu?**

Năm 1931, Erich Hückel trả lời câu hỏi này bằng một phép tính mà bạn làm được trên một tờ giấy [@huckel1931]. Ông vứt đi gần như mọi thứ mà tập sách này đã dựng nên, và giữ lại một cái bảng gồm các số không và số một. Trong nửa đầu của chương, bạn sẽ ngạc nhiên vì còn lại nhiều đến thế. Trong nửa sau, bạn sẽ biết cái giá phải trả.

::: figure fig:huc-three-views {fig=q1-12-three-views-benzene width=1}
Benzene qua ba góc nhìn. Bạn sẽ thấy một chất lỏng trong suốt. Phân tử của nó là một vòng phẳng, có một đám mây ở trên và ở dưới. Còn đối với các mức của đám mây này, phân tử là một cái bảng nói rằng nguyên tử nào kề nguyên tử nào.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- biến một phân tử phẳng có liên kết đôi thành một bảng gồm các số không và số một;
- tìm các mức của mạch và của vòng, bằng một công thức và bằng một cái compa;
- nói được vì sao $4n + 2$ electron lấp một vòng thật khéo, và vì sao một hình vuông không ở yên là hình vuông;
- tính điện tích ở mỗi nguyên tử và bậc của mỗi liên kết;
- thử các kết quả bằng nhiệt, độ dài và màu sắc, và nói được mô hình dừng lại ở đâu.

## Bạn đã sẵn sàng chưa?

1. Hai hàm số như nhau nằm cạnh nhau và trộn vào nhau. Hai mức của chúng thay đổi thế nào?
2. Trong ma trận của một phân tử, trên đường chéo có gì, và ở bên cạnh đường chéo có gì?
3. Một electron chạy trên một vòng tròn. Sóng của nó phải theo điều kiện nào, và điều ấy làm gì với các mức nằm trên mức thấp nhất?
4. P1 tìm thấy rằng benzene có ít năng lượng hơn một vòng có ba liên kết đôi riêng rẽ là bao nhiêu?

Đáp án như sau. Câu 1: một mức đi xuống và một mức đi lên. Câu 2: trên đường chéo là năng lượng của từng hàm khi đứng một mình, và bên cạnh là sự ghép giữa hai hàm (@sec:eig-levels, và Chương 7 của tập này). Câu 3: sóng phải khép kín, nghĩa là sau một vòng nó phải gặp lại chính nó. Vì vậy mọi mức nằm trên mức thấp nhất đều đến hai lần, mỗi chiều chạy một lần (Chương 2). Câu 4: 150 kJ/mol (@sec:lew-prize). Nếu hai đáp án đầu là mới đối với bạn, hãy đọc @sec:eig-chains trước. Chương này bắt đầu ở chỗ trang ấy kết thúc.

## Dự đoán

Hãy lấy một electron ra khỏi benzene, hoặc cho thêm một electron vào. Bạn được hai ion, trong đám mây của một ion có năm electron, của ion kia có bảy. Theo mô hình của chương này, đám mây của ion nào mất nhiều hơn?

- A: ion có năm electron, vì thiếu một electron.
- B: ion có bảy electron, vì không còn chỗ tốt nào cho một electron nữa.
- C: hai ion như nhau.

Hãy viết ra chữ cái bạn chọn và một lí do. Đáp án ở @sec:huc-count-the-gain.
