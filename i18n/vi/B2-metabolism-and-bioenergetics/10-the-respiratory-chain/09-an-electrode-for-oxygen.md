---
title: "Để đọc: một điện cực cho oxygen"
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/09-an-electrode-for-oxygen.md
source_hash: 7f0f5706
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một trang để đọc, không phải để làm {#sec:rsp-electrode}

**Trang này để đọc.** Những phép đo như thế thuộc về một phòng thí nghiệm có người được đào tạo và có quy tắc riêng. Trang này không có lượng chất và không có các bước, và nó không đủ để làm việc ấy. Chưa có ai đi thăm một nơi như thế cho cuốn sách này.

Làm sao thấy được một chuỗi hô hấp đang chạy, nếu nó không có màu? Người ta nhìn xem nó ăn gì. Một đầu đo nhỏ đặt trong chất lỏng cho biết còn lại bao nhiêu oxygen.

Đầu đo ấy là một người bạn cũ: một điện cực. Ở bề mặt của platinum, oxygen nhận bốn electron, y như ở Phức hệ IV [@wikipediaclark2026]:

$$ \ce{O2 + 4 e- + 4 H+ -> 2 H2O} . $$

Một lớp da mỏng bằng chất dẻo phủ lên platinum. Nó cho oxygen đi qua và giữ lại gần như mọi thứ khác. Phân tử nào lọt qua được thì nhận ngay electron của mình. Vì vậy dòng điện không còn phụ thuộc vào điện áp nữa. Nó phụ thuộc vào việc oxygen đi qua lớp da nhanh chừng nào, và điều ấy phụ thuộc vào lượng oxygen ở bên ngoài. Trong P7, bạn đã gọi đó là dòng giới hạn (@def:way-limiting-current). Leland Clark tìm ra mẹo này khi ông rất cần đến nó. Ông đã làm một thiết bị đưa oxygen vào máu, và một tạp chí từ chối bài báo của ông, vì ông không đo được máu đã nhận bao nhiêu oxygen [@wikipediaclark2026].

## Đường cong nói gì {#sec:rsp-electrode-curve}

Trên màn hình, một đường đi xuống từ trái sang phải. Độ cao là lượng oxygen còn lại. *Độ dốc* cho biết oxygen được dùng nhanh chừng nào. Hãy nhìn ba đoạn của một đường cong như thế. Các con số do chúng tôi đặt ra cho trang này.

| Đoạn | Oxygen lúc đầu | Oxygen lúc cuối | Mất bao lâu |
| --- | ---: | ---: | ---: |
| 1, trước khi có nhiên liệu | 230 µmol/L | 227 µmol/L | 60 s |
| 2, có nhiên liệu | 227 µmol/L | 167 µmol/L | 60 s |
| 3, gần lúc hết | 167 µmol/L | 0 | 170 s |

*Đoạn 1 nói gì?* Không đường nào nằm ngang hoàn toàn. Chính đầu đo cũng dùng một ít oxygen, và trong chất lỏng lúc nào cũng có thứ gì đó phản ứng. Phải lấy độ dốc sau trừ đi độ dốc này.

*Đoạn 2:* độ dốc là 60 µmol/L trong một phút. Bỏ đi số 3 của đoạn đầu thì còn 57 µmol/L trong một phút, hay 0,95 µmol/L trong một giây. Mỗi $\ce{O2}$ nhận bốn electron, nên trong mỗi lít và mỗi giây có 3,8 µmol electron đi xuống dọc theo chuỗi.

*Đoạn 3:* 167 µmol/L trong 170 s là 59 trong một phút. Độ dốc vẫn như trước, cho đến chút oxygen cuối cùng. Điều này nói gì về Phức hệ IV? Rằng nó nắm oxygen rất chắc. Nó làm việc hết tốc độ ngay cả khi chỉ còn lại rất ít.

## Ở một nơi như thế, ta hỏi gì? {#sec:rsp-electrode-questions}

1. Làm sao bạn biết dòng điện nào nghĩa là "đầy không khí", và dòng nào nghĩa là "không có oxygen"?
2. Khi chưa có gì trong chất lỏng thì độ dốc lớn chừng nào?
3. Ở sát lớp da, chất lỏng có chuyển động đủ nhanh không, và dòng điện ra sao nếu máy khuấy ngừng lại?
4. Trong lúc vẽ đường cong, có không khí lọt vào từ phía trên không?

Câu hỏi 3 là câu hay nhất. Không có dòng chảy, đầu đo ăn hết phần oxygen ở ngay trước lớp da của mình, và báo ít hơn lượng thật. *Một dụng cụ đo ăn chính thứ mà nó đo* là chuyện thường gặp trong hoá học. Ta phải biết nó ăn khoẻ chừng nào.
