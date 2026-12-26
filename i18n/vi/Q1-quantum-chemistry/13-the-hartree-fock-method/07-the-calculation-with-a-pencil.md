---
title: Phép tính bằng bút chì
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/07-the-calculation-with-a-pencil.md
source_hash: f5d0bdd0
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số ở phần so sánh lấy từ một chương trình nhỏ làm tròn như bạn, đến năm chữ số thập phân sau mỗi dòng. Chưa ai làm các trang này bằng bút chì cho chúng tôi.

## Câu hỏi {#sec:scf-lab-work}

Năng lượng của $\ce{HeH+}$ ở 1,4632 bohr là bao nhiêu, và bạn cần bao nhiêu vòng để tìm ra nó?

Trước hết là hai phỏng đoán, viết ra giấy. Sau vòng nào thì chữ số thập phân thứ ba không còn thay đổi nữa? ______ Đến cuối, bao nhiêu trong hai electron sẽ ở helium? ______

::: lab lab:scf-by-hand (Năm vòng cho một phân tử) {kind=activity materials=none}

Bạn cần tấm thẻ trong @fig:scf-card-of-heh, một máy tính bỏ túi có phím căn bậc hai, và trang giấy trong @fig:scf-lab-notebook-page mà bạn chép tay thành năm bản. Hãy dành hai giờ, có nghỉ giữa chừng. Từ sau vòng hai, vòng nào cũng nhanh hơn.

::: figure fig:scf-lab-notebook-page {fig=q1-13-lab-notebook-page width=1}
Trang trống cho một vòng. Các con số trong ô xám lấy từ vòng trước, còn các con số ở mép phải là phần kiểm tra.
:::

**Trước khi bắt đầu.** Hãy tính một lần các con số cố định: $1 - S^2$, dấu ngoặc $(11|22) - \tfrac12(12|12)$, dấu ngoặc $\tfrac32(12|12) - \tfrac12(11|22)$, và lực đẩy giữa các hạt nhân.

**Hãy viết năm chữ số thập phân.** Tấm thẻ có bốn, nhưng mỗi vòng lại trừ những con số gần bằng nhau. Nếu bạn chỉ viết bốn chữ số, chữ số cuối của năng lượng nhảy lên nhảy xuống từ vòng này sang vòng khác, và bạn không thấy được chỗ kết thúc.

**Mỗi vòng.**

1. Chép $P_{11}$, $P_{12}$ và $P_{22}$ từ trang trước. Ở vòng 1, cả ba bằng không.
2. *Kiểm tra.* $P_{11} + 2P_{12}S + P_{22}$ là số electron. Từ vòng 2 trở đi, nó phải là 2,000.
3. Tính $F_{11}$, $F_{22}$ và $F_{12}$ (@eq:scf-f11, @eq:scf-f22, @eq:scf-f12).
4. Tính năng lượng của các electron (@eq:scf-energy-from-p), rồi cộng phần các hạt nhân.
5. Viết phương trình bậc hai (@eq:scf-quadratic), và tìm nghiệm *thấp hơn* của nó.
6. Tính $k$, $c_2$ và $c_1$ (@eq:scf-ratio).
7. *Kiểm tra.* Đặt $c_1$, $c_2$ và $\varepsilon$ vào dòng thứ hai của phương trình: $F_{12}c_1 + F_{22}c_2$ và $\varepsilon(Sc_1 + c_2)$ phải khớp nhau đến chừng 0,0001. Bước 6 chỉ dùng dòng thứ nhất, nên đây là một phép thử thật sự.
8. Tính $P$ mới, rồi lật trang.

Dừng khi năng lượng kể cả hạt nhân thay đổi ít hơn 0,0002 $E_\mathrm{h}$.

**Rồi thay đổi một điều.** Bắt đầu lại với cả hai electron ở helium: $P_{11} = 2$ và hai số kia bằng không. Làm hai vòng. Bây giờ bạn đến gần bao nhiêu?

:::

## So sánh {#sec:scf-lab-compare}

Hãy làm phần của bạn trước. Đây là kết quả của chương trình của chúng tôi với năm chữ số thập phân.

| Vòng | $P_{11}$ | $P_{12}$ | $P_{22}$ | $F_{11}$ | $F_{12}$ | $F_{22}$ | kể cả hạt nhân | $\varepsilon$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | −2,65270 | −1,34720 | −1,73180 | | −2,67401 |
| 2 | 1,72694 | 0,25961 | 0,03903 | −1,39026 | −0,97310 | −0,74282 | −2,7748 | −1,50444 |
| 3 | 1,33423 | 0,51659 | 0,20002 | −1,45132 | −1,04335 | −0,80340 | −2,8595 | −1,58801 |
| 4 | 1,28987 | 0,53840 | 0,22473 | −1,45800 | −1,05000 | −0,80996 | −2,8605 | −1,59663 |
| 5 | 1,28641 | 0,54002 | 0,22669 | −1,45854 | −1,05051 | −0,81049 | −2,8605 | −1,59731 |

Chữ số cuối của bạn có thể lệch vài đơn vị. Nếu một con số lệch ở chữ số thập phân thứ hai, hãy tìm theo thứ tự này. Bạn có lấy nghiệm thấp hơn không? Có dấu trừ trước $F_{12}$ ở bước 6 không? Bạn có dùng một nửa $P_{11}$ trong $F_{11}$ và trọn $P_{11}$ trong $F_{22}$ không?

**Kết thúc.** −2,8605 $E_\mathrm{h}$, sau bốn lần tính năng lượng. Khi giữ mọi chữ số trong các tích phân thì là −2,8607. Khoản chênh 0,0002 $E_\mathrm{h}$, tức 0,5 kJ/mol, là do tấm thẻ chỉ có bốn chữ số thập phân. Việc làm tròn trên trang giấy của bạn chỉ làm thay đổi chữ số thập phân cuối.

**Các electron.** 1,530 ở helium và 0,470 ở hydrogen.

**Khởi đầu thứ hai.** Trang đầu có $F_{11} = -1{,}3455$ và $\varepsilon \approx -1{,}438$, còn trang thứ hai có năng lượng −2,856. Khi khởi đầu không có lực đẩy, sau hai vòng bạn mới ở −2,775. Vậy một phỏng đoán tốt hơn giúp bạn bớt được một vòng.

**Bài thực hành này bỏ qua điều gì.** Bạn đã dùng khoảng cách 1,4632 bohr mà không tìm xem khoảng cách nào tốt nhất. Bạn đã dùng một hàm ở mỗi nguyên tử. Và trong con số nào của bạn cũng có đám mây trung bình. Bạn còn cách sự thật bao xa thì đã biết từ @sec:scf-never: chừng 0,12 $E_\mathrm{h}$.
