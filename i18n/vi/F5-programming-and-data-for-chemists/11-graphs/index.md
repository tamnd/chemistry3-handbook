---
title: Phân tử là đồ thị
source: content/F5-programming-and-data-for-chemists/11-graphs/index.md
source_hash: 6fc274ca
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:gph-opening {fig=f5-11-opening-line-and-rings width=1}
Cholesterol viết thành một dòng 47 kí tự và vẽ thành hình. Trong hình, bốn vòng hiện ra ngay. Bạn có tìm được chúng trong dòng chữ không?
:::

Đây là cholesterol, đúng như một chương trình nhận được từ cơ sở dữ liệu:

```text
CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C
```

Có chữ cái, có dấu ngoặc, có tám chữ số và một dấu của liên kết đôi. Không có hai chữ cái nào đứng thành vòng. Chúng không thể đứng thành vòng, vì chúng đứng thành hàng. Vậy mà khi bạn đưa dòng này cho một chương trình nhỏ, nó trả lời ngay: bốn vòng.

Nó không có mắt, và chẳng ai vẽ hình cho nó xem. Hỏi nó tìm ra bằng cách nào, bạn chỉ nhận được một phép trừ. Chương trình lấy từ dòng chữ ra hai số nguyên, 28 và 31, rồi lấy số thứ hai trừ số thứ nhất. Sau đó nó cộng thêm 1.

28 cái gì, và 31 cái gì? Và vì sao hiệu của chúng lại biết chuyện về các vòng?

::: figure fig:gph-three-views {fig=f5-11-three-views-caffeine width=1}
Caffeine nhìn theo ba cách. Bột trắng nằm yên trong lọ đóng kín. Chương trình chỉ nhận được hai danh sách ở bên phải, không có hình dạng nào cả.
:::

Trong chương này, bạn viết một phân tử theo cách mà chương trình giữ nó: thành hai danh sách. Bạn đọc một dòng SMILES vào hai danh sách ấy, từng kí tự một. Bạn điền những hydrogen mà không ai viết ra, đếm các vòng, và tìm xem liên kết nào nằm trong vòng. Cuối cùng, trước mặt bạn có hai dòng, và bạn hỏi chúng là một phân tử hay hai. Câu hỏi cuối này nghe dễ nhất. Nó lại khó nhất.

Như mọi khi trong tập này, bút chì đi trước, chương trình theo sau. Kết quả in ra nào cũng có sẵn trên trang, nên không có máy tính bạn vẫn theo được.

## Mục tiêu

Sau chương này bạn có thể:

- viết một công thức khung bất kì thành hai danh sách, rồi từ hai danh sách vẽ lại nó;
- đọc một dòng SMILES vào hai danh sách, với một ngăn xếp cho các dấu ngoặc và một chỗ chờ cho các chữ số;
- điền các hydrogen, và lấy được công thức phân tử từ dòng chữ;
- đếm vòng bằng một phép trừ, chứng minh phép trừ ấy đúng, và nói liên kết nào nằm trong vòng;
- chứng minh hai đồ thị khác nhau, và nói vì sao chứng minh chúng giống nhau lại tốn công hơn.

## Bạn đã sẵn sàng chưa?

1. Trong công thức khung, ở các đỉnh không có chữ nào. Ở một đỉnh có gì, và nó mang bao nhiêu hydrogen?
2. Hãy đọc to `CC(C)O`. Dấu ngoặc nói gì?
3. Trong `C1CCCCC1`, chữ số 1 đứng hai lần. Nó làm gì?
4. Ba tờ giấy nằm thành một chồng, và bạn chỉ được đụng vào tờ trên cùng. Tờ nào được đặt xuống đầu tiên?

Trả lời. Câu 1: ở một đỉnh có một nguyên tử carbon, và nó mang đủ số hydrogen để có bốn liên kết (@def:ske-skeletal-formula). Câu 2, bạn đọc: một carbon, nối với một carbon, trên đó có carbon thứ ba mọc ra thành nhánh, rồi đường đi tiếp tục từ carbon thứ hai đến một oxygen (@sec:smi-branch). Đó là propan-2-ol. Câu 3: hai nguyên tử mang cùng một chữ số thì nối với nhau, vậy đây là một vòng sáu (@def:smi-ring-number). Câu 4: tờ dưới cùng. Thứ đặt xuống sau cùng được lấy đi trước tiên (@def:hlo-stack).

## Dự đoán

Hãy vẽ naphthalene: hai vòng sáu carbon có chung một cạnh. Nó có mười nguyên tử và mười một liên kết. Bây giờ, lấy tẩy xoá dần từng liên kết một. Chỉ có một quy tắc: hình không lúc nào được rời thành hai mảnh, và không nguyên tử nào được mất liên kết cuối cùng của nó. Bạn xoá được bao nhiêu liên kết thì phải dừng?

Viết ra một con số. Rồi thử lại, xoá theo một thứ tự khác. Bạn có được cùng con số ấy không? @sec:gph-take-away có câu trả lời, và có cả lí do vì sao không thứ tự nào hơn được thứ tự nào.
