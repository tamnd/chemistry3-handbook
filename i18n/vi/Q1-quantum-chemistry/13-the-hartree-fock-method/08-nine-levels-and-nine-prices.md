---
title: Chín mức và chín cái giá
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/08-nine-levels-and-nine-prices.md
source_hash: 7ed3bb31
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần giấy kẻ ô, thước kẻ và máy tính bỏ túi. Các mức do một chương trình tính ra, còn các cái giá là số đo được. Chưa có người nào làm bài này cho chúng tôi.

## Câu hỏi {#sec:scf-data-question}

Định lí Koopmans nói rằng electron đầu tiên có giá $-\varepsilon$ của mức cao nhất có electron. Điều này có đúng với chín nguyên tử không, và nó kém nhất ở đâu?

::: lab lab:scf-the-price-of-an-electron (Chín mức và chín cái giá) {kind=data data=atoms-hf}

**Các con số.** $-\varepsilon$ lấy từ một định thức với bộ cc-pV5Z. Các orbital của hai chiều spin được phép khác nhau. Các số đo được là năng lượng ion hoá thứ nhất [@kramida2024]. Tất cả tính bằng $E_\mathrm{h}$.

| Nguyên tử | $-\varepsilon$ | Đo được | Ion được tính lại |
| --- | --- | --- | --- |
| He | 0,918 | 0,904 | 0,862 |
| Li | 0,196 | 0,198 | 0,196 |
| Be | 0,309 | 0,343 | 0,296 |
| B | 0,319 | 0,305 | 0,296 |
| C | 0,439 | 0,414 | 0,397 |
| N | 0,571 | 0,534 | 0,511 |
| O | 0,522 | 0,500 | 0,442 |
| F | 0,680 | 0,640 | 0,575 |
| Ne | 0,850 | 0,792 | 0,722 |

**Việc của bạn.**

1. **Đoán trước đã.** Định lí kém nhất ở đâu: ở nguyên tử nhỏ nhất, ở giữa, hay ở cuối?
2. **Đồ thị.** Vẽ cái giá đo được theo chiều ngang và $-\varepsilon$ theo chiều đứng, cả hai từ 0 đến 1. Vẽ đường thẳng mà trên đó hai số bằng nhau.
3. **Đường thẳng.** Đặt thước qua điểm 0 và qua giữa các điểm của bạn. Độ dốc của nó là bao nhiêu?
4. **Nguyên tử kém nhất.** Với mỗi nguyên tử, chia $-\varepsilon$ cho cái giá đo được. Tỉ số nào xa 1 nhất? Về phía nào?
5. **Chỗ trũng.** Từ nitrogen (nitơ) sang oxygen (oxi), cái giá giảm. Định lí có biết điều này không?
6. **Cột cuối.** Ở đây ion được tính lại, với các orbital của riêng nó. Điều này xoá đi một trong hai sai số của định lí. Các con số có tốt hơn không? Tất cả chúng nằm về phía nào?
7. **Lời kết luận của bạn.** Viết ba câu: tốt đến đâu, lệch về phía nào, và vì sao cách làm cẩn thận hơn lại không phải là cách tốt hơn.

:::

## So sánh {#sec:scf-data-compare}

Hãy làm phần của bạn trước.

- **Đường thẳng.** Độ dốc chừng 1,04. Định lí đòi hơi nhiều, chừng 4 phần trăm.
- **Nguyên tử kém nhất.** Beryllium (beri), với 0,90, và nó lệch về phía kia. Mọi nguyên tử từ boron (bo) đến neon nằm giữa 1,04 và 1,07.
- **Chỗ trũng.** Có: 0,571 và 0,522. Trong oxygen, electron 2p thứ tư phải chung orbital với một electron khác, và định thức biết lực đẩy mà điều đó gây ra.
- **Cột cuối.** Cả chín con số đều *quá nhỏ*. Với boron, carbon (cacbon) và nitrogen, chúng tốt hơn định lí. Với helium, beryllium, oxygen, fluorine (flo) và neon, chúng kém hơn.

**Lí do.** Cách tính lại ion chỉ còn một sai số. Đám mây trung bình không thấy hai electron tránh nhau thế nào. Nguyên tử có nhiều cặp hơn ion, nên chính nguyên tử nằm quá cao, và cái giá ra quá nhỏ. Định lí thì có thêm một sai số thứ hai ngược dấu, vì nó không cho các electron khác lại gần hơn. Hai sai số gần như triệt tiêu nhau.

Còn beryllium? Hai electron ngoài của nó có các orbital 2p ở ngay gần, và chúng dùng được các orbital ấy để tránh nhau. Vì vậy ở đó đám mây trung bình bỏ sót nhiều hơn so với ở các nguyên tử nhẹ khác. Chương 14 trở lại với nguyên tử này.

**Các số liệu không nói được gì.** Đây là chín nguyên tử, và electron nào cũng được lấy ra từ phía ngoài. Với một phân tử, hoặc với một electron ở sâu bên trong, hai sai số có độ lớn khác. Trong @exr:scf-prices-of-water, bạn kiểm tra điều đó.

**Bạn sẽ đo gì tiếp theo?** Hãy lấy một electron ra khỏi orbital 1s của neon. Định lí cho 32,77 $E_\mathrm{h}$, tức 892 eV. Khi ấy tất cả các electron khác chịu một hạt nhân mạnh hơn gần một đơn vị điện tích. Bạn nghĩ cái giá đo được sẽ cao hơn hay thấp hơn?
