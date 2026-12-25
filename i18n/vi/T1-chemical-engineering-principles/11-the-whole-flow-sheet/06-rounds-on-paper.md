---
title: Sáu vòng trên giấy
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/06-rounds-on-paper.md
source_hash: b8b64746
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã đọc về các vòng. Bây giờ hãy tự đi vài vòng. Khi chính tay mình đã đi hết một vòng, bạn sẽ nhìn vòng ấy khác đi.

**Chưa có người nào làm thử.** Chúng tôi đã tính các con số, nhưng chưa có bạn đọc nào đi hết trang này giúp chúng tôi.

## Bao nhiêu vòng thì bạn tin? {#sec:wfs-rounds-on-paper}

**Câu hỏi.** Bạn cần bao nhiêu vòng thì mới dám đánh cuộc về dòng tuần hoàn? Hãy đoán trước: ______ vòng nếu bắt đầu từ vòng rỗng, và ______ vòng nếu bắt đầu với 500 mol chất phản ứng.

::: lab lab:wfs-rounds (Sáu vòng và một bước nhảy) {kind=activity materials=none}

Bạn cần giấy kẻ ô, bút chì, thước kẻ và máy tính bỏ túi. Việc này mất khoảng một giờ. Làm hai người thì vui hơn, vì mỗi người có thể bắt đầu từ một chỗ khác.

Quy tắc là các quy tắc của @ex:wfs-rounds. Mỗi vòng có 99 mol chất phản ứng và 1 mol argon đi vào và gặp phần quay về. Một phần năm chất phản ứng phản ứng. Trong phần còn lại, và trong argon, cứ 40 phần thì 39 phần quay về.

::: figure fig:wfs-paper-lab-rounds {fig=t1-11-paper-lab-rounds width=1}
Bảng trống cho sáu vòng, có một hàng cho bước nhảy và một hàng cho phép kiểm tra. Bạn cần hai bảng, mỗi chỗ bắt đầu một bảng.
:::

1. Chép bảng của @fig:wfs-paper-lab-rounds thành hai bản.
2. *Chỗ bắt đầu thứ nhất:* vòng rỗng, 0 mol và 0 mol. Đi sáu vòng. Giữ hai chữ số sau dấu phẩy cho chất phản ứng và bốn chữ số cho argon.
3. *Chỗ bắt đầu thứ hai:* 500 mol chất phản ứng và không có argon. Lại đi sáu vòng. Nếu có hai người, mỗi người nhận một chỗ bắt đầu.
4. Vẽ cả hai đường cong của chất phản ứng lên một tờ giấy, số vòng sang phải và số mol lên trên. Chừa chỗ đến 550 mol.
5. Nhìn hai đường cong, rồi kẻ một đường mảnh ở độ cao mà bạn nghĩ chúng sẽ gặp nhau. Ghi con số ấy lại. Đó là số bạn đánh cuộc.
6. Bây giờ hãy nhảy. Lấy hai vòng đầu của mỗi bảng và dùng @eq:wfs-jump, một lần cho chất phản ứng, một lần cho argon.
7. Đi một vòng từ chỗ bạn đã đáp xuống. Nó có quay về đúng như lúc đi không?
8. Kiểm tra đích bằng đường bao quanh cả nhà máy: bao nhiêu chất phản ứng và argon đi vào, và bao nhiêu được dùng hoặc đi ra?
9. So số bạn đánh cuộc với kết quả của bước nhảy.

:::

## Xử lí số liệu

Hãy tự đi các vòng của mình trước. Đây là các vòng của chúng tôi.

| Vòng | Từ 0: chất phản ứng, mol | Argon, mol | Từ 500: chất phản ứng, mol | Argon, mol |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 77,22 | 0,9750 | 467,22 | 0,9750 |
| 2 | 137,45 | 1,9256 | 441,65 | 1,9256 |
| 3 | 184,43 | 2,8525 | 421,71 | 2,8525 |
| 4 | 221,08 | 3,7562 | 406,15 | 3,7562 |
| 5 | 249,66 | 4,6373 | 394,02 | 4,6373 |
| 6 | 271,95 | 5,4963 | 384,55 | 5,4963 |

Một đường cong đi từ dưới lên, đường kia đi từ trên xuống. Đích nằm giữa hai đường, ở 351 mol. Sau sáu vòng, đường trên gần đích hơn nhiều. Đó không phải là công của phương pháp. Nó bắt đầu ở gần hơn.

Bước nhảy cho 351,0 mol từ cả hai phía, và 39,0 mol cho argon. Nếu số của bạn lệch một hai mol, hãy xem lại số chữ số. Nếu chỉ giữ hai chữ số sau dấu phẩy, argon có thể rơi vào 32 hoặc 47 mol.

Còn phép kiểm tra: 99 mol chất phản ứng đi vào. Trong thiết bị phản ứng, $0{,}2 \times (99 + 351) = 90$ mol được dùng. Sau đó còn 360 mol, và cứ 40 phần thì 1 phần rời đi, tức là 9 mol. $90 + 9 = 99$. Với argon, 1 mol đi vào, và $40/40 = 1$ mol đi ra.

Còn số bạn đánh cuộc thì sao? Sau sáu vòng, hai đường cong chỉ còn chừa khoảng giữa 272 và 385 mol, và đích phải nằm trong đó. Nếu bạn đã để ý xem mỗi đường cong lại nhanh thế nào thì số của bạn tốt hơn điểm chính giữa. Khi ấy mắt bạn đã làm một bước nhảy mà không cần công thức.

## Thay đổi một điều

- Bắt đầu với 351 mol chất phản ứng và 0 mol argon. Cột nào đứng yên?
- Nhờ một người bạn lén thay một con số của nhà máy, đi hai vòng rồi chỉ cho bạn xem bốn kết quả. Bạn có tìm ra con số ấy không?
