---
title: Entropy dư
source: content/P6-statistical-thermodynamics/09-leftover-entropy/index.md
source_hash: 83ae0528
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là hai cuốn sổ ghi cùng một thứ. Cuốn thứ nhất bắt đầu từ nước đá ở gần 0 K, cộng từng lượng nhiệt cho đến khi nước đá thành hơi nước, và kết thúc ở entropy 185,4 J/(K mol). Cuốn thứ hai bắt đầu từ một phân tử hơi nước duy nhất cùng với phổ của nó, và kết thúc ở 188,7. Sau lưng cuốn nào cũng là những phòng thí nghiệm giỏi. Vậy 3,3 còn thiếu nằm ở đâu?

::: figure fig:lef-opening {fig=p6-09-opening-two-accounts width=1}
Hai cuốn sổ của một mol hơi nước ở 25 °C và 1 bar, tính bằng J/(K mol). Trái: từ nhiệt. Phải: từ phổ. Con số bên phải lớn hơn 3,3.
:::

Tập P2 và P3 đã cho bạn thấy khoảng hụt này, cùng với câu trả lời ngắn: nước đá giữ lại một ít entropy, ngay cả ở 0 K (@sec:why-ice-keeps, @sec:low-ice-rest). Trong chương này, bạn tự làm phần việc nằm sau câu trả lời ấy. Bạn dò cả hai cuốn sổ của @fig:lef-opening, từng dòng một. Rồi bạn *đếm* các cách mà một mẩu nước đá có thể nằm, đếm hết, ban đầu bằng bút chì và sau đó bằng một chương trình. Và bạn hỏi còn những tinh thể nào khác cũng giữ lại một phần, và vì sao.

Hãy mở ngăn đá tủ lạnh và lấy ra một khay nước đá. Trông các viên đá đúng là hình ảnh của trật tự. Các nguyên tử oxygen bên trong quả thật đứng rất ngay ngắn. Các nguyên tử hydrogen thì không.

::: figure fig:lef-three-views {fig=p6-09-three-views-ice width=1}
Nước đá theo ba cách nhìn. Trái: một viên đá lấy từ khay. Giữa: các nguyên tử oxygen có trật tự, với các nguyên tử hydrogen nằm trên những đường nối giữa chúng. Phải: cũng quy tắc ấy, vẽ thành mũi tên trên một mạng lưới, sẵn sàng để đếm.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- lập cả hai cuốn sổ cho entropy của hơi nước, và nói dòng nào có thể giấu một sai sót;
- nói hai quy tắc cho các nguyên tử hydrogen trong nước đá, và tìm ra lỗi trong một hình vẽ;
- đếm các cách của nước đá bằng phép đếm ngắn của Pauling, và nói nó ăn gian ở chỗ nào;
- đếm đủ mọi cách của một tấm nước đá nhỏ, và nói các tấm nhỏ cho biết gì về một tấm lớn;
- nói tinh thể nào giữ lại entropy ở gần 0 K, và nhiều nhất là bao nhiêu;
- nói định luật thứ ba hứa điều gì, và không hứa điều gì.

## Bạn đã sẵn sàng chưa?

1. Từ nhiệt dung, bạn tìm ra entropy bằng cách nào?
2. Entropy của một chất khí có những phần nào?
3. $S = k\ln W$ nói gì khi chỉ có một cách?
4. Trong một đám đông, một phần $p$ ở trạng thái này, phần còn lại ở trạng thái kia. Như thế một mol có bao nhiêu cách?

Các câu trả lời là: chia nhiệt dung cho $T$ rồi lấy diện tích (@eq:low-area). Bay, quay, dao động, và đôi khi cả các electron (@sec:stp-entropy-parts). Entropy bằng không. Logarit của số cách là $-N\left[p\ln p + (1-p)\ln(1-p)\right]$ (@eq:thr-shares).

## Dự đoán

Một phân tử nước nằm trong nước đá. Nó có bốn láng giềng, mỗi láng giềng ở trên một trong bốn đường nối. Nó có hai nguyên tử hydrogen, và mỗi nguyên tử phải chỉ dọc theo một đường nối. Phân tử có thể nằm theo bao nhiêu cách: 2, 4 hay 6? Hãy viết lựa chọn của bạn ra. Rồi đến một câu khó hơn: nếu phân tử *nào* cũng có chừng ấy cách, thì một tinh thể mười phân tử có số cách gấp mười, hay bằng con số ấy luỹ thừa mười, hay là một số khác?
