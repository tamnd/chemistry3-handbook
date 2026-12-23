---
title: Mười hai hàng của một cửa hàng
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/09-twelve-rows-from-a-shop.md
source_hash: 459d4978
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành với các trang web.** Bạn cần bảng dưới đây, một cây bút chì, và các trang của PubChem. Một chương trình đã so bảng này với các bản ghi, còn chưa có người nào làm thử bài này. Bạn không cần chất nào, chỉ cần các mã của chúng.

## Câu hỏi

Một cửa hàng gửi cho bạn danh sách mười hai chất. Người gõ nó đã mệt. Bạn tin được những hàng nào? Danh sách này do chúng tôi đặt ra, cửa hàng cũng vậy, nhưng các lỗi trong đó thuộc những loại bạn đã gặp trong chương này. Trước hết hãy đoán: chữ số kiểm tra sẽ tìm ra mấy lỗi?

::: lab lab:smi-sixty-keys (Ai đã gõ danh sách này?) {kind=data data=f4-names}

**Bảng số liệu.** Con số ở cột cuối dẫn đến bản ghi. Địa chỉ của trang là `pubchem.ncbi.nlm.nih.gov/compound/` với con số ấy ở cuối.

| | Chất | Số CAS | InChIKey | Bản ghi |
| -- | ------------- | ----------- | ------------------------------ | -------- |
| 1 | caffeine | 58-08-2 | RYYVLZVUVIJVGH-UHFFFAOYSA-N | 2519 |
| 2 | ethanol | 64-17-5 | LFQSCWFLJHTTHZ-UHFFFAOYSA-N | 702 |
| 3 | citric acid | 77-92-9 | KRKNYBCHXYNGOX-UHFFFAOYSA-N | 311 |
| 4 | acetic acid | 64-19-7 | QTBSBXVTEAMEQO-UHFFFAOYSA-M | 176 |
| 5 | vanillin | 112-33-5 | MWOOGOJBHIARFG-UHFFFAOYSA-N | 1183 |
| 6 | salicylic acid | 69-77-2 | YGSDEFSMJLZEOE-UHFFFAOYSA-N | 338 |
| 7 | (−)-carvone, bạc hà lục | 6485-40-1 | ULDHMXUKGWMISQ-VIFPVBQESA-N | 439570 |
| 8 | L-alanine | 56-41-7 | QNAYBMKLOCPYGJ-REOHCLBHSA-N | 5950 |
| 9 | iron(III) oxide | 1309-37-1 | LIKBJVNGSGBSGK-UHFFFAOYSA-N | 518696 |
| 10 | cisplatin | 14913-33-8 | LXZZYRPGZAFOLE-UHFFFAOYSA-L | 5702198 |
| 11 | β-D-glucose | 492-61-5 | WQZGKKKJIJFFOK-VFUOTHLCSA-N | 64689 |
| 12 | paracetamol | 103-90-2 | RZVAJINKPMORJF-UHFFFAOYSA-N | 1983 |

**Việc của bạn.**

1. **Khi chưa vào mạng.** Kiểm tra cả mười hai số CAS bằng chữ số cuối. Số nào bị loại?
2. **Vẫn chưa vào mạng.** Nhìn chữ cái cuối và phần giữa của mỗi khoá. Với ba chất, bạn biết nhiều hơn những gì các chữ cái nói: một acid có phải là ion của nó không, và một chất có tay thì khoá có ghi tay không? Hãy đánh dấu những chỗ trông lạ.
3. **Các bản ghi.** Mở trang của từng chất. Tìm đến phần *Names and Identifiers* (tên và mã). So khoá trước, rồi tìm số CAS trong danh sách.
4. Với mỗi hàng, viết một trong ba từ: *đúng*, *sai*, hoặc *hỏi*. Nếu là hàng sai, hãy nói mã ấy là của chất nào, nếu bạn tìm ra.
5. **Có hai hàng cần nhiều hơn một câu đúng hay sai:** 9 và 10. Hãy nhớ lại InChI làm gì với một liên kết đến kim loại (@sec:smi-chance).

:::

## So sánh

Năm hàng sai, sáu hàng đúng, và một hàng khiến bạn phải hỏi. @fig:smi-shop-list cho biết phép thử nào tìm ra lỗi nào.

::: figure fig:smi-shop-list {fig=f4-12-which-test-finds-it width=1}
Năm hàng sai và bốn phép thử. Ô tô kín nghĩa là phép thử ấy tìm ra lỗi.
:::

- **Hàng 5: chữ số kiểm tra tìm ra.** Tổng của 112-33 là 24, nên chữ số cuối phải là 4. Hai chữ số đã đổi chỗ, và số của vanillin là 121-33-5.
- **Hàng 6: chữ số kiểm tra không tìm ra.** Tổng của 69-77 là $7 + 14 + 27 + 24 = 72$, và chữ số cuối là 2. Con số ấy lọt qua, nhưng nó không có trong bản ghi của salicylic acid. Số đúng là 69-72-7. Chữ số kiểm tra và láng giềng của nó đã đổi chỗ, mà chúng chênh nhau 5. Đó là kẽ hở mà @der:smi-check-digit còn để lại.
- **Hàng 4: chữ cái cuối.** M nghĩa là bớt một $\ce{H+}$. Đây là khoá của ion trong một muối, còn hàng này nói về acid.
- **Hàng 7: tay.** Phần đầu trùng nhau, nên công thức và các liên kết đều đúng. Phần giữa là của carvone kia, carvone của caraway. Nếu bạn đặt hàng theo khoá này, kẹo cao su của bạn sẽ có vị bánh mì đen.
- **Hàng 10: chỉ con người mới tìm ra.** Chữ số kiểm tra đúng. Khoá đúng. Số CAS thậm chí có mặt trong bản ghi. Nhưng bản ghi ấy giữ cả hai dạng dưới một khoá, và 14913-33-8 là số của dạng *trans*, không phải là thuốc. Bạn phải đọc xem tên nào đi với số nào.
- **Hàng 9: hỏi.** Số CAS đúng, còn khoá thì khác với bản ghi. Ở đây không ai sai cả. Cửa hàng vẽ các ion, còn bản ghi có liên kết. Công thức cho bạn biết cả hai hình vẽ đều là $\ce{Fe2O3}$.
- **Hàng 11: đúng.** Có điều, trong bản ghi có thể có một số khác đứng đầu: 9001-37-0, là số của một enzyme.

Vậy chữ số kiểm tra tìm ra một lỗi trong năm. Sau con số 91 phần trăm của @ex:smi-caught, kết quả này nghe thật kém. Hai con số ấy trả lời hai câu hỏi khác nhau. 91 phần trăm là cho những lần gõ nhầm một phím. Người mệt của chúng ta còn mắc những lỗi khác: chép từ nhầm dòng, và lẫn hai chất sinh đôi. Không chữ số nào báo trước được những chuyện ấy.

## Thay đổi một điều

- Tra mười hai chất này trong Wikipedia. Khi chúng tôi đọc các trang ấy vào tháng 12 năm 2026, ô thông tin về iron(III) oxide có cùng khoá với PubChem. Với glucose, nó ghi một khoá có phần giữa là GASJEMHNSA. Phần đầu thì trùng với hàng 11. Người làm ra khoá ấy đã để ngỏ điều gì? Chương 6 có hai vòng của glucose.
- Chọn thêm mười cái tên trên các bao gói ở nhà và tự lập một danh sách, trong đó có hai lỗi. Đưa nó cho một người bạn. Bạn chỉ cần các nhãn, nên bao gói nào cũng cứ để nguyên, không mở. Nếu bạn còn là trẻ em, hãy để chất tẩy rửa và thuốc cho người lớn lo.
- Giả sử cửa hàng được thêm một cột vào danh sách. Cột nào sẽ tìm ra nhiều lỗi nhất: khối lượng mol, SMILES, hay tên trong một thứ tiếng khác?
