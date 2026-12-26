---
title: Phép quay trên giấy kẻ ô
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/06-turns-on-squared-paper.md
source_hash: ae15a751
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lên kế hoạch bài thực hành này trên giấy và tính mọi điểm bằng một chương trình. Chưa ai vẽ nó. Nếu bạn làm, hãy cho chúng tôi biết chỗ nào không ổn.

**Câu hỏi.** Bốn con số có quay được một hình vẽ không? Và một người chỉ thấy hình vẽ có tìm ra được đó là phép nào không?

:::: lab lab:mtx-graph-paper-turns (Bốn ma trận và một hình tam giác) {kind=home kit=kitchen adult=false materials="paper 5 pieces"}

Bạn cần năm tờ giấy kẻ ô, bút chì, cục tẩy và thước kẻ. Bài này mất khoảng 40 phút. Lúc cuối có một người thứ hai giúp vài phút. Nếu không có ai, ngày mai bạn hãy tự làm người thứ hai của mình.

::: safety

- **Bút chì.** Đặt bút xuống khi đi lại, và giữ đầu nhọn xa mắt.
- **Trẻ nhỏ và vật nuôi.** Cục tẩy thì nhỏ. Trong phòng không có trẻ dưới sáu tuổi và không có con vật nào khi cục tẩy còn để bên ngoài.
- **Nếu có người bị mắc một mẩu trong họng và không thở được, hoặc đã nuốt thứ gì, hãy gọi số cấp cứu của nước bạn ngay lập tức** [@poisoncontrolfirstaid2026]. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số cấp cứu của nước bạn vào đây trước khi bắt đầu: ______
- **Đồ mang trên người:** không cần gì đặc biệt. Ở đây không có gì bắn ra hay vỡ thành mảnh, nên kính bảo hộ có thể để yên trong hộp.
- **Vứt và cất:** khi làm xong, các tờ giấy bỏ vào thùng giấy. Giữ tờ đầu tiên cho đến khi bạn đọc xong @sec:mtx-trace.

:::

**Chuẩn bị.**

1. Trên mỗi tờ, kẻ hai trục qua tâm, $x$ sang phải và $y$ lên trên. Cho mỗi bước là 1 cm. Bạn cần bảy bước về mỗi phía.
2. Trên tờ thứ nhất, vẽ một tam giác có các đỉnh (1; 1), (5; 1) và (1; 3). Viết P, Q và R bên cạnh chúng. Hai cạnh ngắn của nó dài 4 và 2, nên tam giác này khác với ảnh của nó trong gương.

**Tính và vẽ.**

3. Đây là bốn ma trận, viết theo các hàng. A: (0; −1) và (1; 0). B: (−1; 0) và (0; 1). C: (0; 1) và (1; 0). D: (0,8; −0,6) và (0,6; 0,8).
4. Với mỗi ma trận, tính chỗ mới của P, Q và R. Hàng nhân cột: số mới thứ nhất là hàng thứ nhất nhân các số cũ, số mới thứ hai là hàng thứ hai nhân các số cũ.
5. Vẽ tam giác mới lên một tờ riêng, và viết P, Q và R vào các đỉnh mới. Viết chữ cái của ma trận vào *mặt sau* tờ giấy, và không viết chữ nào khác ở mặt trước.

**Thử lại trước khi đi tiếp.**

6. Đo ba cạnh của mỗi tam giác mới. Chúng phải dài như trước: 4,0 cm; 2,0 cm và khoảng 4,5 cm. Nếu có cạnh nào không đúng thì có một phép tính sai.

**Người đọc thứ hai.**

7. Đưa cho người thứ hai tờ đầu tiên và một trong bốn tờ kia. Đừng nói đó là ma trận nào. Câu hỏi là: *phép nào đưa tam giác thứ nhất đến tam giác này? Phép quay ư, vậy quay bao nhiêu độ? Hay phép gương, vậy cái gương nằm ở đâu?*
8. Người thứ hai được dùng thước đo góc, và được áp hai tờ vào nhau rồi soi lên ánh sáng ban ngày, nhưng không hướng về phía Mặt Trời. Ghi câu trả lời lại, rồi lật tờ giấy lên.

**Thêm một lần nữa.**

9. Làm A rồi làm C, với những điểm bạn đang có. Cả hai gộp lại là một phép nào? Bây giờ làm C rồi làm A.

::::

::: figure fig:mtx-lab-grid {fig=f7-05-lab-grid-sheet width=0.85}
Tờ giấy đầu tiên: bảy bước về mỗi phía, và tam giác P, Q, R.
:::

**Bạn sẽ thấy gì.**

| Ma trận | P | Q | R | Phép |
| ------ | ----------- | ----------- | ----------- | ------------------------------ |
| A | (−1; 1) | (−1; 5) | (−3; 1) | quay 90° |
| B | (−1; 1) | (−5; 1) | (−1; 3) | gương nằm trên trục thẳng đứng |
| C | (1; 1) | (1; 5) | (3; 1) | gương nằm trên đường qua tâm ở 45° |
| D | (0,2; 1,4) | (3,4; 3,8) | (−1,0; 3,0) | quay khoảng 37° |

: Các đỉnh của tam giác sau mỗi ma trận.

Ở bước 9, A rồi C cho phép gương trên trục *nằm ngang*: P đến (1; −1). C rồi A cho phép gương trên trục *thẳng đứng*, tức là B. Thứ tự là quan trọng.

**Kết quả chính xác đến đâu?** Với thước kẻ, bạn đọc một điểm chính xác đến khoảng nửa milimét. Trên một cạnh 4 cm, sai số ấy làm góc lệch đi gần một độ. Vậy với D, câu trả lời của bạn nên nằm trong khoảng từ 36° đến 38°.

**Chưa được à?** Nếu tam giác đã quay sang phía kia, thì bạn đã đọc các số của một hàng như một cột (@pit:mtx-row-column). Nếu nó hẹp lại hoặc to ra, hãy tìm một dấu trừ bị mất. Nếu người thứ hai nói "phép quay" với B, hãy hỏi về các chữ: trên tờ đầu tiên, từ P bạn đi đến Q rồi đến R ngược chiều kim đồng hồ. Còn trên tờ này thì sao?

**Đổi một thứ.** Lấy các hàng (2; 0) và (0; 1), rồi vẽ tam giác. Điều gì giữ nguyên, điều gì không? Vì sao không phân tử nào có thể có một phép như thế?
