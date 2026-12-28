---
title: Nhiễu
source: content/A3-instrumental-analysis/02-noise/index.md
source_hash: 4a4d8ffd
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:noi-opening {fig=a3-02-opening-last-digit width=1}

Một cốc, một cái đèn, mỗi giây một số đọc, trong 200 giây. Không ai chạm vào thứ gì. Một mô hình.

:::

Một cốc trà đứng trong một cái máy đo. Nắp đã đậy. Màn hình ghi 0,5127. Một giây sau nó ghi 0,5131, rồi 0,5122. Không có gì thay đổi cả. Vẫn cốc ấy, vẫn cái đèn ấy, vẫn giờ ấy, vậy mà chữ số cuối không bao giờ chịu đứng yên (@fig:noi-opening).

Máy hỏng ư? Bạn có thể mua một cái tốt hơn. Chữ số cuối của nó cũng run, chỉ lùi thêm một hàng về bên phải. Một cái máy *hoàn hảo* thì có đứng yên không?

Hãy ra ngoài trời tìm câu trả lời. Trời đang mưa, mưa đều và không có gió. Trong vườn có hai cái lều đứng cạnh nhau, mái bằng và rộng như nhau. Có người đếm số giọt rơi trúng mỗi mái trong cùng một phút. Mái này 97 giọt, mái kia 108.

Mái nào bị đếm sai?

Không mái nào cả. Chương này nói về mười một giọt chênh nhau ấy. Bạn sẽ biết một chỗ chênh như thế phải lớn chừng nào, dù người đếm có hoàn hảo. Bạn sẽ học cách làm nó nhỏ đi bằng lòng kiên nhẫn, và biết mỗi bước tốn bao nhiêu. Rồi đến tin xấu. Có một kiểu sai khác, mà lòng kiên nhẫn không chữa được, chỉ nuôi cho nó lớn thêm.

::: figure fig:noi-look-here {fig=a3-02-look-here-first width=1}

Hãy nhìn đây trước. Số lần đọc tăng dần từ trái sang phải. Một sai số nhỏ dần và một sai số lớn dần. Bạn sẽ làm gì? Thang đo và phép tính nằm ở @sec:noi-when-to-stop. Một mô hình.

:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được một số đếm photon, ion hay giọt mưa phải run bao nhiêu;
- phân biệt trong một bản ghi ba kiểu run: nhanh, chậm, và đi về một phía;
- nói được cái hộp nào trong năm cái hộp đã gây ra nó;
- tính được trung bình của $n$ số đọc lợi bao nhiêu, và điều gì phải đúng thì mới có cái lợi ấy;
- tìm được số lần đọc mà quá mức đó, đọc thêm một lần là có hại;
- nói được một đường trơn trên màn hình đã giấu bạn điều gì.

## Bạn đã sẵn sàng chưa?

Bạn cần độ lệch chuẩn (@def:sca-standard-deviation) và trung bình của nhiều số đọc (@law:sca-mean-of-many) trong tập F3, Chương 3. Bạn cần logarit cơ số mười, và năm cái hộp của Chương 1 trong tập này: nguồn, mẫu, bộ chọn, đầu dò, con số.

1. Ba số đọc là 3, 5 và 7. Trung bình và độ lệch chuẩn của chúng là bao nhiêu?
2. Các lần cân đơn lẻ phân tán với độ lệch chuẩn 0,6 g. Trung bình của chín lần cân phân tán bao nhiêu?
3. $\sqrt{10\,000}$ là bao nhiêu, và $\log_{10}\sqrt{10\,000}$ là bao nhiêu?
4. Trong cái hộp nào ánh sáng biến thành dòng điện?

Các câu trả lời là: 5 và 2; 0,2 g; 100 và 2; trong đầu dò.

## Dự đoán

Một số đọc của một cái máy run với độ lệch chuẩn 5. Bạn muốn 0,5. Phải lấy trung bình của bao nhiêu số đọc?

- Mười.
- Năm mươi.
- Một trăm.

Hãy viết câu trả lời của bạn ra, cùng một câu nêu lí do. @sec:noi-price sẽ cho bạn biết.
