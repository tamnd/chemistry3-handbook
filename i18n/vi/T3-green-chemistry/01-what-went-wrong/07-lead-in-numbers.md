---
title: "Thực hành dữ liệu: chì qua các con số"
source: content/T3-green-chemistry/01-what-went-wrong/07-lead-in-numbers.md
source_hash: bc651f15
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đường cong đi xuống cho bạn biết lúc nào có một cái gì đó có tác dụng. Nó có cho biết *cái gì* có tác dụng không?

**Chưa có người nào làm thử.** Bài này cần giấy, bút chì và thước. Các con số lấy từ những báo cáo công khai, và chưa có lớp nào làm với chúng.

::: lab lab:www-lead-in-numbers (Chì trong xăng, 1973 đến 1996) {kind=data data=T3/lead-in-petrol}
**Câu hỏi.** Chì rời khỏi xăng nhanh thế nào, và bạn thấy được bậc nào của luật trong các con số?

**Dữ liệu.** Cục Khảo sát Địa chất Hoa Kỳ cho lượng chì trong xăng và trong ắc quy ô tô, cứ năm năm một lần [@sznopek2006]. Các giới hạn lấy từ ba thông cáo báo chí của cơ quan môi trường [@epalead1973; @epalead1985; @epa1996]. Thư mục `data/T3/lead-in-petrol` chứa chúng trong ba bảng nhỏ.

| Năm | Chì trong xăng, t | Chì trong ắc quy, t |
| --- | ---: | ---: |
| 1975 | 189 000 | 635 000 |
| 1980 | 128 000 | 645 000 |
| 1985 | 46 000 | 841 000 |
| 1990 | 16 000 | 1 020 000 |

| Từ | Giới hạn, gam trong một gallon | Tính trên |
| --- | ---: | --- |
| tháng 7 năm 1975 | 1,7 | tất cả xăng |
| tháng 7 năm 1976 | 1,2 | tất cả xăng |
| tháng 7 năm 1977 | 0,9 | tất cả xăng |
| tháng 7 năm 1978 | 0,6 | tất cả xăng |
| tháng 7 năm 1985 | 0,5 | xăng có chì |
| tháng 1 năm 1986 | 0,1 | xăng có chì |

**An toàn.** Bạn chỉ cần giấy và thước. Xăng cũ, sơn cũ và ắc quy cũ ở đâu thì để yên ở đó.

**Cách làm.**

1. Vẽ lượng chì trong xăng theo năm, và nối các điểm bằng những đoạn thẳng.
2. Đọc trên hình xem lúc nào còn một nửa lượng của năm 1975. Lúc nào còn một phần tư, và lúc nào còn một phần tám?
3. Từ năm 1975 đến năm 1990, tất cả có bao nhiêu tấn chì đi vào xăng? Hãy lấy diện tích dưới các đoạn thẳng của bạn.
4. Đến năm 1978, giới hạn đã giảm từ 1,7 xuống 0,6. Đó là giảm bao nhiêu lần? Đến năm 1980, lượng chì đã giảm bao nhiêu lần? Hãy so sánh.
5. Lượng chì trong ắc quy tăng lên. Vậy sự thay đổi có uổng công không?

**Bạn ghi lại gì.** Ba năm, một khối lượng, hai hệ số, và một câu cho bước 5.
:::

## Đường cong nói gì? {#sec:www-lab-lead}

Hãy che phần này lại cho đến khi bạn vẽ xong các đoạn thẳng.

*Các nửa.* Còn một nửa vào năm 1982, một phần tư vào cuối năm 1984 và một phần tám vào mùa thu năm 1988. Vậy nửa đầu mất bảy năm, và hai nửa sau mất ba và bốn năm. Vì chỉ có một điểm cho mỗi năm năm, mỗi mốc này có thể lệch đi một năm.

*Khối lượng.* Ba dải là 793, 435 và 155 nghìn tấn. Tất cả là 1,4 triệu tấn đi vào xăng *sau khi* luật đã bắt đầu. Đó là cái giá của việc giảm chậm, và nó không hiện ra trong một câu như "chì đã giảm 92 phần trăm".

*Các hệ số.* Trên giấy, trong ba năm giới hạn đã xuống còn 35 phần trăm. Trong năm năm, lượng chì xuống còn 68 phần trăm. Vậy tờ giấy nhanh hơn cái ống. Một lí do nằm trong thông cáo báo chí năm 1985: giới hạn khoảng 0,5 g đã bị hoãn đến những năm 1980 đến 1982 [@epalead1985]. *Ngày ghi trong luật là một kế hoạch. Đường cong cho thấy chuyện đã xảy ra.*

*Ắc quy.* Chúng chứa nhiều chì hơn hẳn lượng chì từng có trong xăng. Nhưng chì của chúng nằm trong một cái hộp kín, và phần lớn quay trở lại. Năm 2002, bốn phần năm lượng chì tinh luyện của cả nước đến từ kim loại cũ, phần nhiều là từ ắc quy cũ [@sznopek2006]. Xăng thì đưa chì qua ống xả đúng một lần và không bao giờ gặp lại nó. Cùng một kim loại, một lối ra khác.

Bây giờ trở lại câu hỏi ở đầu bài. Đường cong có cho bạn biết cái gì có tác dụng không? Trong những năm ấy có hai chuyện cùng xảy ra: các giới hạn giảm xuống, và những chiếc xe cũ còn chạy được với chì đi vào bãi sắt vụn. Một đường cong không tách được hai nguyên nhân. Bạn sẽ cần số xe cũ của mỗi năm.
