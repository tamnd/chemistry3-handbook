---
title: Những orbital cần đến chính mình
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/01-orbitals-that-need-themselves.md
source_hash: 60aba150
translator: agent:vi-2026-12
reviewed_by: ""
---

Một electron và một hạt nhân: bài toán ấy có công thức. Thêm electron thứ hai thì không còn công thức nào nữa. Hai electron đẩy nhau, và lực đẩy phụ thuộc vào chỗ của cả hai trong cùng một khoảnh khắc. Mục này thay lực đẩy ấy bằng một thứ mà cây bút chì xử lí được. Rồi nó tìm cách bắt đầu.

## Lực đẩy của một đám mây {#sec:scf-push-of-a-cloud}

Ở Chương 8, bạn đã để mỗi electron của helium chuyển động trong *đám mây* của electron kia. Hãy nhìn lại bước ấy, vì bây giờ nó trở thành một phương pháp.

Một electron điểm, cách hạt nhân 0,5 bohr, đẩy như một điểm. Đến gần nó thì lực đẩy tăng mãi không dừng. Nếu dùng lực đẩy này, electron của bạn phải biết trong từng khoảnh khắc electron kia đang ở đâu. Đám mây thì không đòi hỏi như vậy. Vẫn là điện tích ấy, nhưng được trải ra theo cách mà bình phương của orbital quy định. Lực đẩy của nó trơn tru ở mọi nơi (@fig:scf-mean-of-the-other).

::: figure fig:scf-mean-of-the-other {fig=q1-13-mean-of-the-other width=1}
Năng lượng của lực đẩy dọc theo một đường thẳng đi qua nguyên tử helium. Nét đứt: electron kia là một điểm, cách hạt nhân 0,5 bohr về bên phải. Nét liền: electron kia là một đám mây quanh hạt nhân. Ở xa thì hai đường trùng nhau. Ở gần điểm ấy thì không.
:::

Lực đẩy của đám mây lớn bao nhiêu? Với hàm đơn tốt nhất của helium, $\mathrm{e}^{-\zeta r}$ với $\zeta$ = 1,6875, nó bằng 1,69 $E_\mathrm{h}$ ở hạt nhân và không hơn nữa, 0,91 ở 1 bohr và 0,50 ở 2 bohr. Ở 2 bohr thì gần như cả đám mây đã nằm bên trong, và từ đó trở ra nó tác dụng như thể tất cả nằm ở tâm.

Vậy quyết định đầu tiên của phương pháp là:

**Mỗi electron chuyển động trong lực đẩy của đám mây trung bình của tất cả các electron khác.**

Quyết định này sai ở một điểm, và bạn nên nhớ điều đó cho đến hết tập sách. Electron thật tránh nhau trong từng khoảnh khắc. Trong mô hình, một electron chỉ biết *trung bình* thì các electron khác ở đâu. Nếu có lúc cả hai electron của helium cùng ở bên phải, đám mây không nhận ra. Cái giá của điều này nhỏ, chừng một phần trăm năng lượng, và nó là đề tài của Chương 14.

## Hết vòng này đến vòng khác {#sec:scf-round-trip}

Quyết định ấy, khi làm đến cùng, chính là **phương pháp Hartree-Fock**. Khi thay điểm bằng đám mây, mỗi electron có một phương trình của riêng nó, với một lực đẩy cố định ở trong. Phương trình cho một electron thì bạn giải được. Nhưng lực đẩy cần các đám mây, đám mây là bình phương của các orbital, và orbital lại là thứ bạn đang tìm. Phương trình cần chính đáp án của nó làm đầu vào.

Bạn đã gặp những phương trình như thế trong F1. Ở đó bạn đưa đáp án trở lại vào phương trình, và cái ra được là phỏng đoán tiếp theo (@sec:apx-back-in). Dưới đây là ý tưởng ấy, dùng cho electron.

::: algorithm alg:scf-round-trip (Chuyến đi vòng) {concept=hartree-fock-method}
1. **Đoán.** Chọn một orbital cho mỗi cặp electron. Orbital xấu cũng được.
2. **Dựng.** Bình phương các orbital để có các đám mây. Tính lực đẩy của các đám mây, rồi cộng nó vào phần chuyển động và phần lực hút của các hạt nhân.
3. **Giải.** Giải phương trình cho một electron trong lực đẩy này. Bạn được các orbital mới.
4. **So.** Các đám mây mới có giống các đám mây cũ không, đến số chữ số mà bạn cần? Nếu không, mang các đám mây mới trở lại bước 2.
5. **Dừng.** Bây giờ các orbital tạo ra đúng lực đẩy đã tạo ra chúng.
:::

::: figure fig:scf-round-trip {fig=q1-13-round-trip width=1}
Vòng tròn. Phỏng đoán tạo ra lực đẩy, lực đẩy tạo ra các orbital mới, và các orbital mới là phỏng đoán tiếp theo. Lối ra là câu hỏi ở phía dưới.
:::

::: definition def:scf-self-consistent (Tự hợp) {concept=self-consistent-field lean="none: một từ để gọi chỗ kết thúc của một vòng tròn"}
Một đám mây là tự hợp nếu các orbital mà bạn tính trong lực đẩy của nó cho lại đúng đám mây ấy. Lực đẩy của một đám mây như thế là **trường tự hợp**.
:::

Tên gọi này là của Douglas Hartree, người đã đi con đường này cho các nguyên tử vào năm 1927 [@wikipediahartreefock2026]. "Trường" là lực hút và lực đẩy mà một electron chịu. "Tự hợp" nói rằng chỗ kết thúc khớp với chính nó. Từ ấy không nói rằng chỗ kết thúc là đúng.

Trong @fig:scf-walk-the-circle, bạn có thể đi vòng tròn này cho $\ce{HeH+}$, mỗi lần một bước. Hãy nhìn xem các con số thay đổi thế nào: vòng thứ hai thay đổi nhiều, vòng thứ ba một chút, và từ vòng thứ năm trở đi thì không thấy gì nữa.

::: figure fig:scf-walk-the-circle {fig=q1-13-walk-the-circle width=1 interactive=walk-the-circle}
Sáu vòng cho $\ce{HeH+}$. Bên trái: bao nhiêu trong hai electron ở chỗ helium. Bên phải: năng lượng. Trên màn hình, bạn tự đi từng bước và chọn được các electron ở đâu lúc bắt đầu.
:::

**Khi nào thì dừng?** Điều đó tuỳ vào điều bạn muốn biết. Hãy nói trước bạn chấp nhận sai số lớn bao nhiêu, và dừng khi cả một vòng thay đổi ít hơn mức ấy. Có hai điều giúp bạn ở đây.

- Đừng chỉ nhìn năng lượng. Gần đến cuối, năng lượng xê dịch ít hơn đám mây nhiều. Lí do bạn đã biết từ Chương 7: ở điểm thấp nhất, một sai số nhỏ trong hàm số chỉ làm năng lượng tốn thêm bằng bình phương của nó.
- Một vòng thay đổi ít thì chưa phải là lời hứa. Nếu mỗi vòng xoá đi chín phần mười sai số thì phần còn lại nhỏ. Nếu mỗi vòng chỉ xoá một phần mười thì sau một thay đổi nhỏ có thể còn cả một quãng đường dài.

## Khi vòng tròn đung đưa {#sec:scf-swing}

Cuộc đi có luôn kết thúc không? Không. Hãy kéo hai nguyên tử của $\ce{H2}$ ra xa nhau 5 bohr, và bắt đầu bằng một đám mây hơi lệch: 1,10 electron ở nguyên tử trái và 0,90 ở nguyên tử phải. Orbital tiếp theo sẽ làm gì? Nó tránh phía có đông electron hơn. Vậy nó nghiêng sang phải, và nghiêng nhiều hơn mức orbital đầu đã nghiêng sang trái: bên trái còn 0,84. Orbital sau nữa nghiêng trở lại, còn mạnh hơn. Sau tám vòng thì gần như cả hai electron nhảy từ bên này sang bên kia ở mỗi vòng (@fig:scf-swing).

::: figure fig:scf-swing {fig=q1-13-a-round-trip-that-swings width=1}
Hydrogen ở 5 bohr. Màu cam: mỗi vòng lấy nguyên đám mây mới, và cuộc đi đung đưa ngày càng mạnh. Màu xanh: mỗi vòng lấy một nửa đám mây cũ và một nửa đám mây mới. Cuộc đi dừng lại với một electron ở mỗi nguyên tử.
:::

Ở khoảng cách này, hai hàm số hầu như không chạm nhau, nên không có gì giữ orbital ở giữa, và lực đẩy muốn gì được nấy. Vòng nào cũng đáp lại vòng trước quá mạnh. Người lái xe bẻ tay lái quá đà cũng gặp rắc rối này.

Cách chữa cũng lâu đời như thế. Chỉ bẻ tay lái một nửa thôi: đưa một nửa đám mây cũ và một nửa đám mây mới vào vòng sau. Cách này gọi là *trộn*. Trong hình, nó biến một cuộc đi chạy xa mãi thành một cuộc đi xong sau năm vòng. Các chương trình làm khéo hơn. Chúng nhìn lại vài vòng gần nhất và đoán xem cuộc đi đang hướng về đâu. Nhưng một chương trình in ra "not converged" (chưa hội tụ) thì đang nói với bạn đúng điều mà đường màu cam nói, và trộn là việc nên thử đầu tiên.

Còn một lời cảnh báo nữa. Khi cuộc đi dừng lại, các orbital khớp với chính chúng. Điều này làm năng lượng *phẳng* theo mọi hướng, như ở đáy một thung lũng. Nhưng một cái đèo giữa hai ngọn núi cũng phẳng. Máy tính tìm được một chỗ đứng yên thì chưa chứng tỏ rằng không có chỗ nào thấp hơn (@exr:scf-three-starts).

::: check chk:scf-circle
1. Trong @alg:scf-round-trip, bước nào chứa sai số của phương pháp, còn những bước nào chỉ có sai số của phép tính?
2. @fig:scf-check-stop có các vòng của một phép tính. Bạn cần năng lượng chính xác đến 1 kJ/mol, tức 0,0004 $E_\mathrm{h}$. Bạn dừng sau vòng nào? Còn nếu bạn cần số electron ở helium chính xác đến 0,001?
3. Nguyên tử hydrogen cần bao nhiêu vòng?
4. Hai nguyên tử của một phân tử giống nhau. Lúc bắt đầu có 1,3 electron ở nguyên tử trái và 0,7 ở nguyên tử phải. Sau một vòng, bên trái còn 0,9. Bạn có nghĩ cuộc đi sẽ kết thúc êm đẹp không?
:::

::: figure fig:scf-check-stop {fig=q1-13-check-stop width=0.95}
Cho câu hỏi 2 của @chk:scf-circle. Các vòng cho $\ce{HeH+}$: năng lượng có cả hạt nhân, và số electron ở helium.
:::
