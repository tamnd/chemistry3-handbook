---
title: Bài tập
source: content/Q2-computational-chemistry/07-too-many-shapes/exercises.md
source_hash: "6d62afc1"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một bảng. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và ghi phỏng đoán lại. Dùng $RT = 2{,}479$ kJ/mol ở 298 K. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:cnf-count-chains {level=1 kind=computation}
Mỗi mạch có bao nhiêu lựa chọn, và bao nhiêu hình dạng khác nhau, nếu hai ảnh gương được tính là một?

- *(a)* Propane
- *(b)* Butane
- *(c)* Hexane. Viết các lựa chọn thành những từ như "a + a".
- *(d)* Lại là hexane. Bây giờ hãy bỏ mọi từ trong đó + và − đứng cạnh nhau.
:::

::: exercise exr:cnf-five-kilojoule {level=1 kind=computation}
Một phân tử có một hình dạng tốt nhất và một hình dạng thứ hai nằm cao hơn 5 kJ/mol.

- *(a)* Hình dạng thứ hai có phần bao nhiêu ở 298 K?
- *(b)* Phần ấy là bao nhiêu nếu nó là một cặp ảnh gương?
- *(c)* Làm lại câu (b) cho 200 K.
- *(d)* Một người bạn nói: "5 kJ/mol là nhiều, nên tớ bỏ hình dạng thứ hai." Khi nào điều này đúng?
:::

::: exercise exr:cnf-far-pull-missing {level=1 kind=context}
Hai phiếm hàm cho năng lượng của ba hình dạng của heptane phía trên hình dạng duỗi thẳng, tính bằng kJ/mol. Các con số là do chúng tôi nghĩ ra.

| Hình dạng | A | B |
| --- | --- | --- |
| một chỗ gập | 3,7 | 2,6 |
| hai chỗ gập | 7,3 | 4,3 |
| cuộn lại | 14,6 | 7,0 |

- *(a)* Một trong hai phiếm hàm không có lực hút tầm xa. Cái nào?
- *(b)* Vì sao chỗ khác nhau lớn dần từ dòng này sang dòng khác?
- *(c)* Cái nào trong hai cái cho nhiều phân tử duỗi thẳng hơn?
:::

::: exercise exr:cnf-same-or-new {level=1 kind=data}
Một cuộc tìm kiếm các hình dạng của một phân tử nhỏ dừng ở bốn kết quả. $A$, $B$ và $C$ là các hằng số quay, và cột cuối là góc xoay của liên kết ở giữa. Các con số là do chúng tôi nghĩ ra.

| Kết quả | Năng lượng, kJ/mol | $A$, $B$, $C$ tính bằng MHz | Góc xoay |
| --- | --- | --- | --- |
| 1 | 0,00 | 8210; 2950; 2610 | 178° |
| 2 | 2,31 | 7105; 3390; 2890 | 64° |
| 3 | 2,31 | 7104; 3390; 2890 | −64° |
| 4 | 2,29 | 7620; 3150; 2540 | 71° |

- *(a)* Có bao nhiêu hình dạng khác nhau?
- *(b)* Hai kết quả nào là ảnh gương của nhau? Bạn nhận ra bằng cách nào?
- *(c)* Kết quả 2 và 4 có năng lượng gần như nhau. Vì sao chúng không phải là cùng một hình dạng?
- *(d)* Mỗi hình dạng nhận $g$ bằng bao nhiêu trong @law:cnf-share?
:::

::: exercise exr:cnf-most-stable {level=1 kind=context}
Đoạn văn này là do chúng tôi nghĩ ra. "Cấu trúc của mạch có sáu liên kết linh động được vẽ bằng tay và tối ưu hoá bằng B3LYP/6-31G\*. Mọi tần số đều thực, vì vậy đây là cấu dạng bền nhất. Moment lưỡng cực của nó là 2,35 D, khớp với giá trị đo được trong pha khí, 2,4 D."

- *(a)* Kết luận nào sai, và các tần số thực chứng minh điều gì?
- *(b)* Mạch này có nhiều nhất bao nhiêu lựa chọn?
- *(c)* Sự ăn khớp của các moment lưỡng cực có phải là một chứng minh cho hình dạng không?
- *(d)* Viết hai câu mà bạn muốn đọc thay cho hai câu đầu.
:::

## Một cây bút chì và một chút thời gian

::: exercise exr:cnf-half-anti {level=2 kind=derivation}
Ở 298 K, 60 phần trăm butane ở dạng anti. Ở nhiệt độ nào thì đúng một nửa?

- *(a)* Đoán trước: 350 K, 480 K hay 800 K?
- *(b)* Tìm ra một công thức cho nhiệt độ mà ở đó một hình dạng thấp và $g$ hình dạng cao hơn như nhau chia đôi số phân tử.
- *(c)* Thay 2,76 kJ/mol và $g = 2$ vào.
- *(d)* Công thức của bạn nói gì khi $g = 1$? Giải thích điều đó bằng lời.
:::

::: exercise exr:cnf-mean-dipole {level=2 kind=computation}
Một phân tử có ba hình dạng. Các con số là do chúng tôi nghĩ ra.

| Hình dạng | $G$, kJ/mol | Số bản | Moment lưỡng cực, D |
| --- | --- | --- | --- |
| 1 | 0,0 | 1 | 1,2 |
| 2 | 2,0 | 2 | 3,0 |
| 3 | 6,0 | 1 | 5,0 |

- *(a)* Đoán trước: moment lưỡng cực trung bình gần 1,2 D hơn hay gần 3,0 D hơn?
- *(b)* Tính các phần ở 298 K, và trung bình của $\mu$.
- *(c)* Một thí nghiệm cho căn bậc hai của trung bình của $\mu^2$. Nó lớn bao nhiêu?
- *(d)* Bạn bỏ được hình dạng nào, nếu 0,1 D là đủ tốt?
:::

::: exercise exr:cnf-how-many-tries {level=2 kind=computation}
Trong cuộc tìm kiếm của chúng tôi cho alanine, thung lũng hiếm nhất được sáu trong 100 chỗ xuất phát tìm đến.

- *(a)* Xác suất để 36 chỗ xuất phát ngẫu nhiên bỏ sót nó là bao nhiêu?
- *(b)* Cần bao nhiêu chỗ xuất phát để xác suất bỏ sót nó chỉ là 1 phần trăm?
- *(c)* Giả sử còn một thung lũng khác, và một chỗ xuất phát tìm đến nó với xác suất 1 phần trăm. Xác suất để 100 chỗ xuất phát của chúng tôi bỏ sót nó là bao nhiêu?
- *(d)* 36 chỗ xuất phát theo quy tắc của chúng tôi tìm được năm thung lũng mà 100 chỗ xuất phát ngẫu nhiên không tìm được. Tất cả đều có hydrogen của nhóm acid quay sang phía kia. Điều này nói gì về giả định đằng sau @law:cnf-missed?
:::

::: exercise exr:cnf-two-methods-two-crowds {level=2 kind=data}
@fig:cnf-problem-hexane có các phần của những hình dạng của hexane theo ba danh sách. Đây là các năng lượng cho pentane, tính bằng kJ/mol phía trên hình dạng duỗi thẳng. "Quy chiếu" là các giá trị tốt ở @sec:cnf-fifteen.

| Hình dạng | Số bản | Quy chiếu | MMFF94 | GFN2-xTB |
| --- | --- | --- | --- | --- |
| một chỗ gập | 4 | 2,57 | 3,08 | 2,37 |
| hai chỗ gập như nhau | 2 | 4,02 | 5,77 | 5,08 |
| hai chỗ gập ngược nhau | 4 | 11,77 | 15,91 | 10,40 |

@ex:cnf-pentane-length nói vì sao hình dạng cuối cùng có bốn bản.

- *(a)* Đoán sai số trước: phần của hình dạng duỗi thẳng theo MMFF94 và theo giá trị quy chiếu khác nhau bao nhiêu trên 100?
- *(b)* Tính phần của hình dạng duỗi thẳng với cả ba danh sách.
- *(c)* Với hình dạng nào thì phần theo GFN2-xTB kém hơn phần của nó cho hình dạng duỗi thẳng?
- *(d)* Nhìn các cột cho hexane trong hình. Với hình dạng có ba chỗ gập như nhau, phương pháp nào gần giá trị quy chiếu hơn?
:::

::: figure fig:cnf-problem-hexane {fig=q2-07-problem-hexane width=1}
Dành cho @exr:cnf-two-methods-two-crowds. Phần của các hình dạng của hexane ở 298 K, từ các năng lượng quy chiếu, của MMFF94 và của GFN2-xTB. Các hình dạng có chỗ va được bỏ ra ngoài.
:::

::: exercise exr:cnf-energy-or-gibbs {level=2 kind=computation views=true}
Một phân tử có hai hình dạng. Ở hình dạng A, một liên kết hydrogen khép một vòng lại. Ở hình dạng B, phân tử mở. Theo năng lượng, A nằm *thấp hơn* B 1,5 kJ/mol. Theo năng lượng Gibbs ở 298 K, nó nằm *cao hơn* 1,0 kJ/mol. Các con số là do chúng tôi nghĩ ra.

- *(a)* Tính phần của A bằng năng lượng.
- *(b)* Tính nó bằng năng lượng Gibbs.
- *(c)* Bạn so cái nào với một phép đo trong pha khí ở 298 K?
- *(d)* Vì sao một vòng có liên kết hydrogen mất entropy? Hãy giải thích một lần bằng chuyển động của các nguyên tử, và một lần bằng số sóng của các dao động.
- *(e)* Bạn chờ đợi điều gì ở 20 K?
:::

::: exercise exr:cnf-crystal-shape {level=2 kind=context views=true}
Một sinh viên lấy chỗ của các nguyên tử của alanine từ một tinh thể và tối ưu hoá chúng bằng B3LYP-D4 như một phân tử riêng lẻ. Sau vài bước, một nguyên tử hydrogen đã chuyển từ nitơ sang một oxygen. Sinh viên nghĩ rằng chương trình có lỗi.

- *(a)* Chuyện gì đã xảy ra?
- *(b)* Phân tử tự do thiếu gì mà tinh thể có?
- *(c)* Vẽ năng lượng theo chỗ của nguyên tử hydrogen này, một lần cho tinh thể và một lần cho phân tử tự do.
- *(d)* Nêu hai cách tính một thứ có thể đem so với tinh thể.
:::

## Cho một buổi tối dài

::: exercise exr:cnf-the-crowd-wins {level=3 kind=derivation}
Một hình dạng nằm thấp, và $n$ hình dạng khác nằm cao hơn cùng một năng lượng $E$.

- *(a)* Chứng tỏ rằng phần của hình dạng thấp là $1/(1 + n\,\mathrm e^{-E/RT})$.
- *(b)* Cần bao nhiêu hình dạng cao hơn để một nửa số phân tử ở trong chúng? Tính cho 5 kJ/mol ở 298 K, và tìm năng lượng ứng với $n = 1000$.
- *(c)* Năng lượng Gibbs của hỗn hợp nằm dưới năng lượng Gibbs của hình dạng thấp bao xa, với hai mươi hình dạng ở 5 kJ/mol?
- *(d)* Một mạch có $n_\mathrm b$ liên kết thì có $n = 3^{n_\mathrm b} - 1$ hình dạng cao hơn. Giả sử tất cả chúng nằm ở $E = n_\mathrm b \times 2$ kJ/mol. Chứng tỏ rằng một mạch dài không bao giờ chủ yếu là duỗi thẳng ở 298 K. Với cái giá nào của một liên kết thì điều này thay đổi?
:::

::: exercise exr:cnf-full-search {level=3 kind=estimation}
Bạn muốn có mọi hình dạng của một mạch có 12 liên kết quay được.

- *(a)* Có bao nhiêu lựa chọn?
- *(b)* Ước lượng thời gian của một cuộc tìm kiếm đầy đủ với một bộ xử lí: 0,05 s cho một hình dạng với trường lực, một phút với GFN2-xTB, ba giờ với một phiếm hàm tốt.
- *(c)* Lập kế hoạch cho một cái phễu xong việc trong vòng một tuần. Bao nhiêu hình dạng được đi vào mỗi bước?
- *(d)* Trường lực có sai số khoảng 5 kJ/mol. Sau bước thứ nhất, bạn để cửa sổ rộng bao nhiêu, và chuyện gì xảy ra nếu nó quá hẹp?
- *(e)* Những hình dạng nào bạn sẽ bỏ ra trước bước thứ nhất, không cần năng lượng nào?
:::

::: exercise exr:cnf-share-to-energy {level=3 kind=data}
Trong một chất khí ở 298 K, người ta đo tín hiệu của hai hình dạng. Ứng với mỗi phân tử ở hình dạng cao có $4{,}0 \pm 0{,}4$ phân tử ở hình dạng thấp. Mỗi hình dạng có một lần. Các con số là do chúng tôi nghĩ ra.

- *(a)* Hiệu năng lượng Gibbs nào ứng với tỉ số ấy?
- *(b)* Cho biết sai số của năng lượng này. Vì sao nó nhỏ hơn nhiều so với sai số của một phép tính tốt?
- *(c)* Một phép tính cho 1,5 kJ/mol, và sai số của nó là 1 kJ/mol. Nó có khớp với phép đo không?
- *(d)* Về sau, có người tìm ra rằng hình dạng cao là một cặp ảnh gương có cùng tín hiệu. Trong câu (a) có gì thay đổi?
- *(e)* Khí được làm lạnh từ 298 xuống 10 K trong vòng một mili giây, và con đèo giữa hai hình dạng cao 45 kJ/mol. Tín hiệu được đọc trong cái lạnh. Phải đưa nhiệt độ nào vào công thức?
:::

::: exercise exr:cnf-one-group-on-a-ring {level=3 kind=data}
Trong methylcyclohexane, nhóm $\ce{CH3}$ có thể chĩa ra ngoài hoặc đứng thẳng lên (@sec:trn-shares). Năng lượng đo được của hình dạng đứng thẳng là 7,3 kJ/mol phía trên hình dạng kia [@booth1976]. MMFF94 cho 5,8 và GFN2-xTB cho 6,3 kJ/mol, cả hai do chúng tôi tự tính.

- *(a)* Tính phần của hình dạng đứng thẳng với mỗi con số trong ba con số ấy.
- *(b)* Năng lượng phải sai bao nhiêu để hình dạng đứng thẳng phổ biến đến một trong mười phân tử?
- *(c)* Vòng có sáu liên kết quay được. Vì sao @law:cnf-count không cho $3^6 = 729$ hình dạng?
- *(d)* Chúng tôi lấy 200 chỗ xuất phát ngẫu nhiên. Với MMFF94, 98 chỗ kết thúc ở dạng ghế có nhóm chĩa ra ngoài, 33 ở dạng ghế có nhóm đứng thẳng, và 69 ở ba hình dạng xoắn nằm cao hơn từ 26 đến 32 kJ/mol. Các con số này có phải là các phần ở 298 K không? Và cần bao nhiêu chỗ xuất phát để xác suất bỏ sót dạng ghế có nhóm đứng thẳng chỉ là 1 phần trăm?
:::

::: figure fig:cnf-problem-axial {fig=q2-07-problem-axial width=0.9}
Dành cho @exr:cnf-one-group-on-a-ring. Hai dạng ghế của methylcyclohexane, với nhóm chĩa ra ngoài và đứng thẳng.
:::
