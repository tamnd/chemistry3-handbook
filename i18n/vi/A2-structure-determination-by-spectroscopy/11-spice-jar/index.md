---
title: Vụ án lọ gia vị
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/index.md
source_hash: 0f8392c9
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:noe-opening {fig=a2-11-opening-two-jars width=1}
Hai cái lọ và hai chất. Cả hai hình vẽ có cùng một vòng và cùng ba nhóm. Chỉ có một nhóm đã đổi chỗ. Chất nào trong hai chất này nằm trong cái lọ không nhãn?
:::

Một tiệm gia vị lâu năm đóng cửa, và những cái lọ cuối cùng của tiệm đến phòng thí nghiệm trong một thùng gỗ. Phần lớn có nhãn. Một cái thì không. Chỉ còn một viền keo trắng cho thấy chỗ trước kia dán tờ giấy. Sau lớp kính là những mảnh vụn khô màu xanh, và nhìn bề ngoài thì đó có thể là cỏ xạ hương, cũng có thể là oregano (kinh giới cay).

Bạn muốn mở nắp ra và dùng mũi để tìm câu trả lời. Người trong phòng thí nghiệm không làm thế, và họ cũng không nếm. Một cái lọ không nhãn có thể chứa bất cứ thứ gì, kể cả thứ mà ngày trước ai đó để dành cho chuột. Vì vậy họ lấy một lượng nhỏ bằng thìa sạch dưới tủ hút, chiết tinh dầu ra khỏi lá rồi tách nó thành các chất. Một trong các chất ấy chiếm phần lớn tinh dầu. Nó có công thức $\ce{C10H14O}$.

Nghe như vụ án đã khép lại, nhưng chưa đâu. Hương của cỏ xạ hương có tên, là thymol. Nó là $\ce{C10H14O}$. Hương của oregano cũng có tên, là carvacrol. Nó cũng là $\ce{C10H14O}$ [@wikipediathymol2026; @wikipediacarvacrol2026]. Cả hai có một vòng benzene. Cả hai vòng mang một nhóm $\ce{CH3}$, một nhóm $\ce{OH}$ và một nhóm nhỏ phân nhánh có ba nguyên tử carbon (@fig:noe-opening).

Cái cân không giúp gì ở đây, vì hai phân tử có cùng khối lượng. Phổ hồng ngoại thấy một OH và một vòng ở cả hai. Phổ carbon có chín vạch ở cả hai, và vòng có ba nguyên tử hydrogen ở cả hai.

Vậy các nhân chứng đồng ý với nhau về mọi điều, trừ một câu hỏi nhỏ. *Nhóm OH ngồi ở chỗ nào trên vòng?* Chương này nói về các chỗ. Trước hết ta viết ra mọi chỗ có thể có. Rồi ta gạch bỏ, cho đến khi chỉ còn một nghi phạm.

(Tiệm, thùng gỗ và cái lọ là chuyện đặt ra. Tờ phổ thì không. Nó được đo năm 2016, và bạn sẽ thấy từng vạch của nó. Khi các manh mối đã nói xong, chúng tôi sẽ cho bạn biết nó thuộc về chất nào trong hai chất.)

::: figure fig:noe-field {fig=a2-11-field-which-place width=1}
Các câu hỏi của tập này, câu của chương này được làm sáng. Các mảnh của phân tử đã biết. Bây giờ câu hỏi là mỗi mảnh ngồi ở đâu.
:::

::: figure fig:noe-look-here {fig=a2-11-look-here-first width=1}
Hãy nhìn chỗ này trước. Trên vòng này chỉ có nhóm OH và hai chỗ sát bên nó được tô màu. Ai ngồi ở đó? Hình vẽ minh hoạ.
:::

## Mục tiêu

Sau chương này bạn có thể:

- viết ra mọi cách để ba nhóm ngồi trên một vòng benzene, và biết chắc là không sót cách nào;
- đọc kiểu của một vòng từ những cái lược của nó, và gạch bỏ những nghi phạm không có kiểu ấy;
- chọn giữa hai nghi phạm bằng một đốm của bản đồ HMBC;
- dùng hiệu ứng Overhauser hạt nhân làm thước đo những khoảng cách ngắn, và nói một hiệu ứng vắng mặt đáng giá bao nhiêu;
- phân biệt một chất với một hỗn hợp, và tính các phần.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Những cái lược trên vòng* (Chương 8). Hai nguyên tử hydrogen sát bên nhau trên vòng tách tín hiệu của nhau khoảng 8 Hz. Nếu giữa chúng có một nguyên tử carbon thì là khoảng 2 Hz, còn nếu chúng đối nhau thì chưa đến 1 Hz. Một bước nhỏ có thể nấp dưới một vạch rộng.

*Ba từ cho hai chỗ* (@def:rin-ortho-meta-para). *Ortho* là sát bên, *meta* là cách một chỗ, *para* là đối nhau.

*Bản đồ HMBC* (Chương 10). Nếu bạn chưa đọc chương ấy thì chừng này là đủ. Tấm bản đồ có các proton theo chiều ngang và các nguyên tử carbon theo chiều dọc. Một đốm nối một nguyên tử hydrogen với một nguyên tử carbon cách nó hai hoặc ba liên kết. Bạn đếm từ nguyên tử hydrogen: H đến C là liên kết thứ nhất.

*Độ dài tính bằng ångström.* $\qty{1}{Å}$ là $\qty{1e-10}{m}$, tức là 100 pm. Một liên kết C-H dài khoảng 1,1 Å, và một liên kết trong vòng dài 1,4 Å.

1. Một vòng benzene mang ba nhóm có bao nhiêu nguyên tử hydrogen?
2. Một tín hiệu của vòng là vạch đôi với 8 Hz. Có bao nhiêu nguyên tử hydrogen ngồi sát bên nguyên tử này?
3. Trong $\ce{CH3-C-C-OH}$, từ một nguyên tử hydrogen của nhóm $\ce{CH3}$ đến nguyên tử carbon mang OH có bao nhiêu liên kết?
4. $2^6$ bằng bao nhiêu?

Câu trả lời là: ba; một; ba (H đến C, C đến C, C đến C); 64.

## Dự đoán

Ba nhóm khác nhau ngồi trên một vòng benzene. Có thể có bao nhiêu chất khác nhau?

- 3
- 6
- 10
- 20

Hãy chọn một số và viết ra trước khi lật trang. Nếu bạn đang cầm bút chì, hãy vẽ bốn chất đầu tiên mà bạn nghĩ đến. @sec:noe-count-them có câu trả lời.
