---
title: Một năm của một con phố
source: content/E2-environmental-chemistry/05-smog/07-one-year-of-a-street.md
source_hash: 29a98a77
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một bài thực hành trên giấy, với những con số thật. Ở Salt Lake City, một trạm đo công cộng ghi lại không khí của một con phố, từng giờ một. Thành phố nằm trong một thung lũng giữa các dãy núi. Chúng tôi lấy 8784 giờ của năm 2024 từ các tệp mở của Cơ quan Bảo vệ Môi trường Hoa Kỳ [@epaairdata2026]. Bạn đã biết chiếc nắp nằm trên thung lũng này vào tháng 12. Vậy vào tháng 7, cũng con phố ấy thì sao?

## Hai ngày làm từ sáu mươi hai ngày {#sec:smg-year}

::: lab lab:smg-one-year-of-a-street (Khói mù nào sống ở đây?) {kind=data data=street-hours}

Bạn cần cái bảng, giấy kẻ ô vuông và một giờ. Các số là trung bình: với mỗi giờ của đồng hồ, lấy trung bình của 31 ngày trong tháng. Giờ ở đây là giờ mùa đông. Các chất khí tính bằng ppb, còn bụi mịn tính bằng µg/m³.

| | Tháng 12 | | | | Tháng 7 | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Giờ** | **NO** | **$\ce{NO2}$** | **$\ce{O3}$** | **Bụi** | **NO** | **$\ce{NO2}$** | **$\ce{O3}$** | **Bụi** |
| 1 | 23,4 | 23,0 | 7,2 | 11,0 | −0,2 | 3,7 | 44,6 | 11,3 |
| 3 | 24,4 | 24,0 | 6,1 | 9,5 | −0,1 | 4,8 | 40,1 | 10,5 |
| 5 | 33,3 | 24,5 | 7,1 | 10,2 | 0,3 | 8,8 | 33,9 | 11,4 |
| 7 | 49,0 | 26,3 | 7,3 | 10,3 | 2,2 | 10,9 | 34,2 | 12,6 |
| 9 | 43,3 | 25,5 | 10,3 | 13,6 | 1,0 | 6,4 | 50,3 | 12,7 |
| 11 | 16,1 | 17,0 | 20,4 | 14,4 | 0,3 | 4,6 | 63,8 | 12,0 |
| 13 | 12,5 | 17,5 | 23,7 | 16,2 | 0,1 | 3,3 | 65,7 | 11,6 |
| 15 | 7,7 | 16,6 | 22,5 | 13,7 | 0,0 | 3,1 | 63,9 | 10,4 |
| 17 | 8,9 | 25,7 | 10,4 | 14,5 | 0,0 | 3,3 | 60,5 | 10,6 |
| 19 | 23,9 | 25,9 | 8,3 | 15,6 | −0,2 | 5,2 | 51,3 | 11,3 |
| 21 | 31,7 | 25,2 | 8,5 | 15,2 | −0,2 | 4,4 | 49,1 | 11,7 |
| 23 | 26,9 | 24,1 | 8,2 | 12,6 | −0,2 | 5,1 | 46,3 | 11,2 |

1. **Dự đoán.** Tháng nào có nhiều ozone hơn, và tháng nào có nhiều NO hơn? Tháng nào bụi tệ hơn? Hãy viết ra trước khi tìm.
2. **Vẽ.** Đặt các giờ dọc cạnh dưới. Vẽ ozone và NO của tháng 12 trên một tờ, của tháng 7 trên một tờ khác, với cùng một thang chia.
3. **Gọi tên.** Tháng nào có dấu hiệu của khói mù mùa đông, và tháng nào có dấu hiệu của khói mù mùa hè? Hãy dùng bảng ở @fig:smg-two-smogs, và nêu hai dấu hiệu cho mỗi loại.
4. **Tổng.** Cộng ozone và $\ce{NO2}$ lúc 7 giờ và lúc 13 giờ, cho cả hai tháng. Trong tháng nào có thứ gì đó *tạo ra* ozone, và trong tháng nào ozone chỉ chui ra khỏi chỗ trốn (@sec:smg-sum)?
5. **Công thức.** Hãy thử tính ozone lúc 13 giờ của tháng 7 bằng @eq:smg-steady. Cái gì chặn bạn lại?
6. **Trung bình và từng ngày.** Bụi của tháng 12 có trung bình 13,0 µg/m³, còn của tháng 7 là 11,4. Trông như hai tháng cùng một loại. Giờ hãy lấy tám ngày dưới chiếc nắp, từ 1 đến 8 tháng 12: 18,9; 22,7; 26,5; 29,4; 34,1; 33,5; 31,9 và 21,2. Trung bình của những ngày này là bao nhiêu, và của 23 ngày kia là bao nhiêu?

:::

## Chúng tôi tìm thấy gì

Đây là kết quả của chính chúng tôi từ bảng ấy. Hãy làm phần của bạn trước.

::: figure fig:smg-one-street {fig=e2-05-one-street-two-smogs width=1}
Con phố của bài thực hành vào tháng 12 và vào tháng 7, cả hai cùng một thang chia. Tháng 12, NO lên cao trong buổi sáng, còn ozone ở thấp. Tháng 7 hầu như không có NO, và ozone phủ cả ngày. Đo được [@epaairdata2026].
:::

*Các cái tên.* Một con phố này có cả hai loại khói mù. Tháng 12 có nhiều NO, ít ozone và, vào một số ngày, nhiều bụi. Tháng 7 hầu như không có NO, và buổi trưa có 66 ppb ozone. Tháng 12, giờ xấu là buổi sáng, còn tháng 7 là sau giữa trưa.

*Tổng.* Tháng 12, ozone và $\ce{NO2}$ là 33,6 ppb lúc 7 giờ và 41,2 ppb lúc 13 giờ. Tháng 7 là 45,1 và 69,0. Vậy trong tháng 12, phần lớn ozone của buổi trưa đã có từ trước, trốn trong $\ce{NO2}$. Trong tháng 7, tổng tăng thêm 24 ppb. Một phần được tạo ra dưới ánh sáng, và một phần từ trên xuống khi chiếc nắp của ban đêm vỡ ra.

*Công thức.* Tháng 7, NO lúc 13 giờ là 0,1 ppb, và lúc 1 giờ là −0,2 ppb. Không có không khí nào chứa ít hơn không có gì. Quanh giá trị 0, máy đo không chắc chắn đến vài phần mười ppb. Ai chia cho 0,1 ± 0,3 thì được bất cứ con số nào mình thích. *Đừng chia cho một số nhỏ cỡ sai số của nó.*

*Trung bình giấu chiếc nắp.* Tám ngày ấy có trung bình 27,3 µg/m³. 23 ngày kia có 8,0, và như thế còn ít hơn tháng 7. Vậy tháng 12 không phải là một tháng nhiều bụi. Đó là một tháng sạch, với chiếc nắp trong vài ngày.

**Số liệu loại bỏ điều gì.** "Không khí xấu là chuyện của mùa đông," và "không khí xấu là chuyện của mùa hè." Ở con phố này, trung bình tám giờ của ozone vượt 70 ppb vào mười hai ngày của năm 2024: một ngày trong tháng 6, bảy ngày trong tháng 7 và bốn ngày trong tháng 8. Và 17 ngày có hơn 20 µg/m³ bụi mịn. Mười bốn ngày trong đó là từ tháng 12 đến tháng 3, một ngày trong tháng 7 và hai ngày trong tháng 9. Về bụi của tháng 7, chính trạm đo cho một lí do: trạm đánh dấu 20 ngày của tháng này là "cháy rừng". Vậy một phần bụi của con phố này không đến từ ống khói mà cũng không đến từ ô tô. Đó là khói của những khu rừng đang cháy, và trung bình 11,4 µg/m³ của tháng 7 có cả phần ấy.

**Số liệu không cho biết điều gì.** Chúng không nói các chất khí đến từ đâu. Chúng không nói gì về con phố bên cạnh, hay về những gì một người đã hít thở khi ngồi trong nhà gần cả ngày. Chúng thậm chí không nói năm 2024 là năm tốt hay năm xấu, vì một năm chỉ là một năm (@sec:ozn-one-year).

*Các con số tốt đến đâu?* Có những giờ bị thiếu, khi có người lau chùi hoặc thử máy đo. Trung bình của 31 ngày vẫn xê dịch vài đơn vị khi bạn lấy một năm khác. Khi đếm mười hai ngày ấy, chúng tôi bỏ các chữ số sau dấu phẩy, nên một ngày với 70,8 ppb không được tính. Nếu tính cả những ngày như thế thì là mười bốn ngày. Đếm ở một giới hạn sắc nét thì bao giờ cũng tuỳ vào những dòng chữ nhỏ như vậy. Các tệp nằm trong `data/E2/street-hours`, cùng với hai con phố nữa, một ở Los Angeles và một ở Riverside. Bạn sẽ gặp lại chúng trong @exr:smg-two-stations.
