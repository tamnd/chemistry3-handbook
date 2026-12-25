---
title: Năng lượng tốt, hàm tồi
source: content/Q1-quantum-chemistry/07-the-variational-principle/05-a-good-energy-and-a-bad-function.md
source_hash: 6a6036df
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phỏng đoán có năng lượng đúng đến một phần nghìn thì trông như một phỏng đoán tốt. Có đúng thế không? Nguyên lí này có một mặt tối, và đó chính là cái bình phương đã giúp ta. Năng lượng tha thứ cho những chỗ sai của đường cong. Vì vậy nó cũng không *báo* cho ta biết về chúng.

## Năng lượng giấu đi điều gì {#sec:gue-what-energy-hides}

Hãy lấy lại những tổng của các hình chuông cho hydrogen, và hỏi chúng câu hỏi thứ hai. Mật độ ở hạt nhân lớn bao nhiêu?

::: example ex:gue-wrong-at-the-nucleus (Cái đỉnh nhọn còn thiếu)
*Mật độ đúng* ở hạt nhân là $1/\pi$ = 0,3183 trên mỗi bohr khối.

*Một hình chuông tốt nhất.* Bình phương độ cao của nó là $(2g/\pi)^{3/2}$. Với $g$ = 0,2829, ta được $0{,}1801^{3/2} = 0{,}0764$ trên mỗi bohr khối.

*Tỉ số* là 0,0764/0,3183 = 0,24. Năng lượng sai 15 phần trăm, còn mật độ này sai 76 phần trăm.

*Hai hình chuông.* Năng lượng lệch 2,8 phần trăm, mật độ lệch 45 phần trăm.

*Bốn hình chuông.* Năng lượng lệch 0,14 phần trăm, mật độ vẫn còn lệch 16 phần trăm.
:::

::: figure fig:gue-good-energy {fig=q1-07-good-energy-bad-tail width=1}
Vẫn những hàm ấy, và hai câu hỏi. Với một đến sáu hình chuông: sai số của năng lượng và sai số của mật độ ở hạt nhân, tính bằng phần trăm, trên thang logarit. Năng lượng tốt lên rất nhanh, còn mật độ thì không.
:::

@fig:gue-good-energy cho thấy cả hai sai số. Từ một đến sáu hình chuông, sai số của năng lượng giảm 1400 lần. Sai số của mật độ giảm 12 lần. Lí do chỉ là hình học đơn giản. Đỉnh nhọn là một chỗ bé tí. Trong quả cầu bán kính một phần mười bohr quanh hạt nhân, người ta chỉ tìm thấy electron trong 0,1 phần trăm số lần đo. Hàm làm gì ở đó thì hầu như không đụng đến năng lượng trung bình. Vì vậy một phương pháp chỉ nhìn vào năng lượng không thấy lí do gì để sửa chỗ ấy.

Cái đuôi ở xa là chỗ thứ hai như thế. Electron ít khi ở đó, và năng lượng hầu như không bận tâm. Nhưng khi hai nguyên tử đến gần nhau thì chính hai cái đuôi chạm nhau trước.

Và ở giữa cũng có thể sai. Đây là một trường hợp với hai đường cong mà bạn tự tính được.

::: example ex:gue-two-guesses (Năng lượng thấp hơn mà vẫn thua)
Hai phỏng đoán cho cái hộp đơn giản. A là $\psi_1 + 0{,}1\,\psi_2$ và B là $\psi_1 + 0{,}05\,\psi_{10}$. Ở trạng thái đúng, electron ở bên trái trong 50 phần trăm số lần đo.

*Năng lượng.* A có $(1 + 0{,}01 \times 4)/1{,}01 = 1{,}030$. B có $(1 + 0{,}0025 \times 100)/1{,}0025 = 1{,}247$. A tốt hơn nhiều.

*Xác suất ở bên trái.* Với A là $\tfrac12 + 2 \times 0{,}1 \times 0{,}4244/1{,}01 = 0{,}584$. Với B, diện tích dưới $\psi_1\psi_{10}$ ở bên trái là 0,0643, và xác suất là $\tfrac12 + 2 \times 0{,}05 \times 0{,}0643/1{,}0025 = 0{,}506$. Bây giờ B tốt hơn nhiều.
:::

Vậy một phỏng đoán có thể thắng về năng lượng và thua ở một câu hỏi khác. Sai số của năng lượng đi theo bình phương của phần góp sai. Sai số của vị trí đi theo chính phần góp ấy (@fig:gue-two-guesses). Nếu bạn chọn các phỏng đoán chỉ theo năng lượng thì bạn biết rằng năng lượng tốt, và ngoài ra bạn chẳng biết được bao nhiêu.

::: figure fig:gue-two-guesses {fig=q1-07-two-guesses width=1}
Hai phỏng đoán A và B cho cái hộp đơn giản, mỗi hình có hàm đúng vẽ bằng nét đứt. A nghiêng sang trái và có năng lượng tốt. B có những gợn sóng nhỏ và nhanh, vẫn ở giữa, và có năng lượng tồi.
:::

Bạn nên làm gì? Hãy hỏi hàm đúng câu mà bạn quan tâm, và theo dõi câu trả lời trong khi họ hàm lớn dần lên. Nếu mật độ ở hạt nhân còn thay đổi thì nó chưa xong, dù năng lượng có đứng yên đến đâu.

## Các mức ở phía trên {#sec:gue-higher-levels}

Ma trận cho nhiều hơn một năng lượng. Với hai hàm nó cho hai, với mười hai hàm nó cho mười hai. Ta mới chỉ dùng số thấp nhất. Các số kia có ý nghĩa gì không?

Có. Xếp từ dưới lên, mỗi số là một giới hạn trên cho mức đúng có cùng số thứ tự. Cái hộp có bậc cho thấy điều này trong @fig:gue-next-levels: giá trị riêng thứ hai đi từ trên xuống 5,1701, cũng như giá trị thấp nhất đi xuống 1,7658. Ta chứng minh cho mức thứ hai. Với các mức còn lại, chứng minh vẫn như thế, chỉ dài lời hơn.

::: derivation der:gue-second-level (Vì sao số thứ hai cũng là một giới hạn)
*Bước 1.* Lấy hai hàm trộn thấp nhất mà ma trận tìm ra, có năng lượng $E_\mathrm{I}$ và $E_\mathrm{II}$. Chúng không xen phủ và không ghép với nhau, vì viết theo chúng thì ma trận nằm trên đường chéo.

*Bước 2.* Trộn chúng thêm một lần nữa, $\phi = a\,\phi_\mathrm{I} + b\,\phi_\mathrm{II}$. Bạn có hai con số. Hãy chọn tỉ số của chúng sao cho $\phi$ *không có phần góp nào* của trạng thái thấp nhất đúng $\psi_1$. Đó là một điều kiện, và một tỉ số còn để ngỏ là đủ cho nó.

*Bước 3.* Năng lượng của $\phi$ này là một trung bình của các mức đúng, kể từ mức thứ hai trở lên. Vậy nó không thấp hơn $E_2$.

*Bước 4.* Năng lượng của cũng hàm $\phi$ ấy là một trung bình của $E_\mathrm{I}$ và $E_\mathrm{II}$, vì hai hàm này không ghép với nhau. Vậy nó không cao hơn $E_\mathrm{II}$.

*Bước 5.* Gộp lại, $E_2 \le E[\phi] \le E_\mathrm{II}$.
:::

::: figure fig:gue-next-levels {fig=q1-07-next-levels width=1}
Mọi năng lượng của ma trận cho cái hộp có bậc, với 1, 2, 3, 4 và 6 viên gạch, phần thấp hơn $20\,E_1$. Các đường nét đứt là các mức đúng. Trong mỗi cột, các mức đều nằm ngay tại đường nét đứt hoặc cao hơn, theo đúng thứ tự.
:::

Một giới hạn trên chưa chắc đã là một giới hạn tốt. Bốn hình chuông của hydrogen đã được chỉnh cho trạng thái thấp nhất. Năng lượng thứ hai của chúng là +0,11 $E_\mathrm{h}$, còn mức đúng tiếp theo thuộc loại này nằm ở −0,125. Đó là một giới hạn đúng, và vô dụng. Nếu bạn muốn một trạng thái kích thích, bạn phải đưa cho ma trận những viên gạch trông giống nó.

Còn một đường nữa để đi lên. Nếu trạng thái bạn cần có tính đối xứng khác với trạng thái thấp nhất thì không phỏng đoán nào có tính đối xứng ấy chứa một phần góp của trạng thái thấp nhất. Với những phỏng đoán như thế, nguyên lí đúng với mức thấp nhất *của tính đối xứng này* (@exr:gue-odd-state).

::: check chk:gue-hidden
1. Một bài báo công bố cho một phân tử một năng lượng đúng đến 0,01 phần trăm. Bài ấy dùng cũng hàm đó để tính xem các electron ở cách một hạt nhân bao xa. Bạn muốn thấy gì trước khi tin con số thứ hai?
2. Trong @ex:gue-two-guesses, năng lượng của $\psi_1 + 0{,}05\,\psi_2$ là bao nhiêu, và electron ở bên trái trong bao nhiêu phần của số lần đo?
3. Một ma trận với ba viên gạch cho các năng lượng 1,8; 5,3 và 10,1. Bạn thêm viên thứ tư. Trong các số này, số nào có thể tăng lên?
:::
