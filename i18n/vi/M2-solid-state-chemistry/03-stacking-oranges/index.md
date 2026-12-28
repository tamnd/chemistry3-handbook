---
title: Xếp cam thành đống
source: content/M2-solid-state-chemistry/03-stacking-oranges/index.md
source_hash: 8114f60b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ccp-opening-pile-of-oranges {fig=m2-03-opening-pile-of-oranges width=1}
Một đống cam trên sạp hàng, do chúng tôi vẽ. Mỗi quả cam ở lớp trên nằm vào chỗ trũng giữa những quả bên dưới. Có đống nào khác chứa được nhiều cam hơn trong cùng một khoảng không gian không?
:::

Một người đi biển hỏi trong một đống đạn đại bác có bao nhiêu viên. Đó là Sir Walter Raleigh, vào khoảng năm 1587, và người được hỏi là Thomas Harriot, nhà toán học trong đoàn thám hiểm của ông [@wikipediaclosepacking2026]. Câu hỏi ấy dễ. Bạn đếm một lớp, rồi lớp kế tiếp, rồi cộng lại.

Harriot cứ nghĩ tiếp về những cái đống. Năm 1606 ông trao đổi thư từ với Johannes Kepler, và năm 1611 Kepler viết một cuốn sách nhỏ về bông tuyết, làm quà mừng năm mới. Trong đó có một câu hỏi khác. Nó không hỏi có bao nhiêu quả bóng nằm trong *đống này*, mà hỏi có *đống nào* chứa được nhiều hơn trong cùng một khoảng không gian không [@wikipediakeplerconjecture2026].

Kepler nói là không. Đống đạn đại bác là đống tốt nhất, và không gì chặt hơn nó. Ai bán cam cũng đồng ý (@fig:ccp-opening-pile-of-oranges).

Ông không đưa ra chứng minh. Chứng minh đến vào năm 1998, gần bốn trăm năm sau. Nó dài đến mức những người phản biện bỏ cuộc sau nhiều năm và nói rằng họ "chắc chắn 99 phần trăm". Từ đó một máy tính đã kiểm tra nó, từng dòng một, xuống tận các quy tắc của logic. Việc ấy xong ngày 10 tháng 8 năm 2014 [@wikipediakeplerconjecture2026; @hales2017].

Chuyện này liên quan gì đến hoá học? Hãy đặt một nguyên tử vào chỗ quả cam. Một mẩu đồng là một đống những quả bóng bằng nhau. Một mẩu magnesium (magie) cũng thế, vậy mà hai đống không giống nhau. Muốn thấy khác ở đâu, bạn phải nhìn vào lớp *thứ ba*.

::: figure fig:ccp-three-views-copper {fig=m2-03-three-views-copper width=1}
Đồng nhìn theo ba cách. Bạn thấy gì: một sợi dây. Các hạt làm gì: những quả bóng xếp thành lớp, vẽ sao cho chúng chạm nhau. Kí hiệu nói gì: ô mạng với cạnh 361,5 pm, và cái tên $Fm\bar 3m$. Ô mạng lấy từ một tệp đo ở nhiệt độ phòng [@cod5000216].
:::

Chương này coi các nguyên tử là những quả bóng cứng. Chúng không phải như thế. Nhưng hình ảnh sai này có ích: với mỗi kim loại, nó chỉ cần đúng một con số, là bán kính, và nó cho biết một xentimét khối nặng bao nhiêu. Chúng ta sẽ thử nó với 23 kim loại.

## Mục tiêu

Sau chương này bạn có thể:

- tính xem những quả bóng lấp bao nhiêu phần của một cái hộp, với bốn cách xếp;
- dựng hai chồng từ cùng những lớp như nhau, và tìm ra khối lập phương trong một chồng;
- nói vì sao cả hai chồng chặt như nhau;
- lấy bán kính của một nguyên tử kim loại từ ô mạng, và lấy khối lượng riêng từ bán kính;
- đọc một chồng dài bao nhiêu cũng được như một hàng chữ cái, và nói mỗi lớp thấy gì ở quanh mình;
- nói điều gì về những cái đống đã được chứng minh, điều gì đo được, và con số nổi tiếng nào không có nghĩa rõ ràng.

## Bạn đã sẵn sàng chưa?

1. Cạnh của khối lập phương là $a$. Đường chéo của một mặt dài bao nhiêu, và đường chéo đi qua tâm của khối dài bao nhiêu?
2. Một ô mạng có một nguyên tử ở mỗi đỉnh và một ở tâm mỗi mặt. Có bao nhiêu nguyên tử thuộc về nó?
3. Một ô mạng của sắt là khối lập phương 286,6 pm có hai nguyên tử. Một mol sắt nặng 55,85 g. Khối lượng riêng của sắt là bao nhiêu?
4. Một tam giác đều có cạnh $d$. Diện tích của nó là bao nhiêu?

Đây là các câu trả lời. Câu 1: $\sqrt2\,a$ và $\sqrt3\,a$. Câu 2: $8\cdot\frac18 + 6\cdot\frac12 = 4$. Câu 3: 7,88 g/cm³. Câu 4: $\frac{\sqrt3}{4}d^2$. Nếu có câu nào chưa ra, bạn hãy đọc khung của nó.

> **Cái gì thuộc về một ô mạng.** Nguyên tử ở đỉnh thuộc về tám ô, nguyên tử trên cạnh thuộc về bốn ô, nguyên tử trên mặt thuộc về hai ô. Vậy hãy đếm $\frac18$, $\frac14$, $\frac12$, và đếm 1 cho nguyên tử nằm bên trong.

> **Khối lượng riêng từ ô mạng.** Lấy khối lượng trong ô mạng chia cho thể tích của nó: $\varrho = Z_\mathrm{f}M/(N_\mathrm{A}V)$. Nếu tính $V$ bằng pm³ và $M$ bằng g/mol thì hãy lấy $6{,}022\times10^{-7}$ cho $N_\mathrm{A}$, và khối lượng riêng ra bằng g/cm³.

> **Hai đường chéo.** Mặt của khối lập phương là hình vuông, nên đường chéo của nó là $\sqrt2\,a$. Đường chéo xuyên lòng khối là cạnh dài của một tam giác với hai cạnh $a$ và $\sqrt2\,a$. Vậy nó bằng $\sqrt{a^2+2a^2}=\sqrt3\,a$.

> **Sáu quanh một.** Trên bàn, quanh một đồng xu có vừa đủ chỗ cho sáu đồng cùng cỡ. Trong kim loại, mỗi nguyên tử có sáu hàng xóm trong lớp của mình, ba ở trên và ba ở dưới. Tập S14 đã xếp các lớp ấy bằng đồng xu (@sec:met-twelve).

## Dự đoán

Hãy đổ muối ăn vào một cái cốc cho đầy đến miệng. Bao nhiêu phần của cái cốc là không khí?

- một phần mười
- một phần tư
- gần một nửa

Hãy ghi lại một trong ba câu, và vì sao bạn nghĩ thế. Ở @sec:ccp-lab-expect, bạn so nó với một phép tính, và nếu thích thì với chính cái cốc của bạn.
