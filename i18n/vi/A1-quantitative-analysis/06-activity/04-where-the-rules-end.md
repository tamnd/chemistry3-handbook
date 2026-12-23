---
title: Các quy tắc hết hiệu lực ở đâu
source: content/A1-quantitative-analysis/06-activity/04-where-the-rules-end.md
source_hash: 43cba3c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quy tắc của mục trước nói rất rõ về muối ăn: càng nhiều muối thì $\gamma$ càng nhỏ. Ta hãy xem muối đồng ý với điều đó được bao lâu.

## Đường cong quay đầu {#sec:act-turns}

Năm 1972 Walter Hamer và Yung-Chi Wu, cũng ở Cục Tiêu chuẩn Quốc gia (National Bureau of Standards), thu thập những gì nhiều phòng thí nghiệm đã đo về các muối có ion mang một điện tích, và lập cho mỗi muối một bảng [@hamer1972]. @fig:act-turns có các con số của họ cho muối ăn, lên đến dung dịch không nhận thêm muối nữa.

::: figure fig:act-turns {fig=a1-06-salt-turns-round width=0.98}
Hệ số hoạt độ trung bình của muối ăn ở 25 °C, với 30 giá trị của bảng, và hai chất khác vẽ bằng nét mảnh. Số liệu: [@hamer1972].
:::

Đường cong đi xuống như nó phải thế, rồi nằm ngang ra, và có điểm thấp nhất ở 1,2 mol/kg với giá trị 0,655. Sau đó nó lại đi lên. Trong dung dịch đầy muối, $\gamma_\pm$ là 1,004. Đám đông đã dày đặc hết mức, thế mà mỗi ion được tính như thể nó không có láng giềng nào!

Hãy nhìn cả hai đường kia. Cả ba chất đều có những ion mang một điện tích. Đến 0,01 mol/kg bạn khó lòng phân biệt chúng. Ở 1 mol/kg, hydrochloric acid có 0,811, muối ăn 0,657 và potassium nitrate 0,444. Bức hình đơn giản chỉ nhìn thấy điện tích, nên nó phải cho cả ba cùng một đường cong. Vượt quá khoảng 0,1 thì bạn tính với bức hình này giỏi đến đâu cũng không quan trọng: nó bỏ sót cái làm cho ba chất khác nhau.

## Nước trở nên khan hiếm {#sec:act-scarce}

Cái gì đẩy đường cong lên? Hãy đếm nước. Một kilôgam có 55,5 mol nước. Trong dung dịch đầy muối có 6,14 mol muối, nên một ion sodium và một ion chloride cùng nhau có chín phân tử nước (@fig:act-scarce). Các ion giữ chặt nước ở sát bên mình. Khi gần như toàn bộ nước đứng cạnh một ion, chẳng còn mấy nước tự do, và các ion xử sự như thể đang ở trong một cái bình nhỏ hơn. Chúng hăm hở rời đi hơn mức mà số lượng của chúng cho biết.

::: figure fig:act-scarce {fig=a1-06-water-gets-scarce width=1}
Nước dành cho một cặp ion, ở 0,1; 1 và 6,1 mol/kg. Ở bên trái, mỗi chấm xanh là mười phân tử, ở hai hình kia là một phân tử. Hình vẽ với số phân tử đã được đếm.
:::

Còn có một hiệu ứng đơn giản hơn: ion có kích thước. Hai ion không thể ở cùng một chỗ, và ở 6 mol/kg thì điều này đáng kể. Cả hai hiệu ứng đẩy lên, còn đám mây kéo xuống. Ở 1,2 mol/kg chúng cân bằng nhau trong một thoáng, và đó là điểm thấp nhất. Với potassium nitrate, sức kéo cứ tiếp tục. Người ta giải thích bằng những ion giữ nước lỏng tay hơn và đến với nhau thành cặp. Đó là những câu chuyện bằng lời. Chúng cho bạn biết một chiều, và không cho bạn con số nào.

## Ba quy tắc trước số liệu {#sec:act-three-rules}

Trong @fig:act-rules, ba quy tắc cố đi theo muối. Định luật giới hạn rời nó trước tiên. Quy tắc ở giữa chỉ có phần hiệu chỉnh thứ nhất, số $1 + \sqrt I$. Nó theo được lâu hơn, rồi chạy tuột xuống dưới, vì trong nó không có gì có thể quay đầu. Quy tắc Davies thì quay đầu. Nhưng nó quay quá sớm, ở 0,4 mol/L, rồi vọt lên. Ở 2 mol/L nó nói 1,02 trong khi muối có 0,67, và ở 6 nó nói 3,6.

::: figure fig:act-rules {fig=a1-06-rules-and-data width=0.98}
Ba quy tắc và các giá trị đo được của muối ăn. Mỗi quy tắc rời số liệu ở một chỗ khác. Số liệu: [@hamer1972]; các đường là tính ra.
:::

| Quy tắc | sai 1 phần trăm ở | sai 5 phần trăm ở | sai 20 phần trăm ở |
| --- | --- | --- | --- |
| định luật giới hạn | 0,006 | 0,04 | 0,21 |
| chỉ có $1 + \sqrt I$ | 0,03 | 0,19 | 1,5 |
| Davies | 0,15 | 0,38 | 0,98 |

Bảng này là cho muối ăn, tính bằng mol/kg, và các con số được đọc giữa những giá trị đo. Với potassium nitrate, Davies đã sai 5 phần trăm ngay ở 0,08, còn với hydrochloric acid thì mãi đến 3,4. Vậy 0,98 không phải là "giới hạn của Davies". Nó là giới hạn của ông cho một muối.

Bạn có thể nghĩ rằng phải có một quy tắc tốt hơn. Có những quy tắc tốt hơn, nhưng chúng không ngắn. Chương trình PHREEQC, mà người ta dùng để tính nước sông và nước mỏ, lấy quy tắc Davies khi nó không biết gì hơn về một ion có điện tích. Cho nước muối đặc nó có một mô hình khác, gọi là mô hình Pitzer [@parkhurst2013]. Mô hình này cần những con số riêng cho sodium với chloride, cho sodium với sulfate, và cứ thế, và mỗi con số ấy đều đến từ các phép đo. Không lí thuyết nào chỉ có ba con số mà làm được việc đó.

## Một bản đồ cho dung dịch tiếp theo của bạn {#sec:act-map}

@fig:act-map đặt tất cả những điều này lên một trang. Hãy đi dọc theo cạnh dưới đến lực ion của bạn, và đọc xem bạn được dùng gì.

::: figure fig:act-map {fig=a1-06-map-of-rules width=1}
Quy tắc nào cho dung dịch nào? Sắc độ đậm nhạt cho biết một quy tắc lệch bao nhiêu với muối ăn. Các tên ở trên đứng tại lực ion của @fig:act-bars. Với những ion có hai hay ba điện tích, quy tắc nào cũng hết hiệu lực sớm hơn, vì sai số của nó trong logarit được tính gấp bốn hay gấp chín lần. Gần nước muối đặc, hàng đầu lại nhạt đi do ngẫu nhiên: ở đó giá trị đo được đi qua 1.
:::

- *Dưới 0,001 mol/L*, như sông Amazon: với các ion có một điện tích, hãy quên đám đông đi. Bạn mất chưa đến 4 phần trăm.
- *Đến 0,01 mol/L*: định luật giới hạn là đủ.
- *Đến khoảng 0,2 mol/L*, như máu và phần lớn các dung dịch đệm: Davies. Với hai và ba điện tích, hãy chờ đợi một sai số lớn hơn.
- *Trên 0,5 mol/L*, như nước biển: không có quy tắc ngắn nào. Hãy tìm những hằng số mà ai đó đã đo trong chính thứ nước này. Cho nước biển có những bảng như thế. Cho chén nước chấm trên bàn ăn của bạn thì không.

Còn một lối ra thứ hai, và đó là lối của phần lớn các phòng thí nghiệm. Đừng hiệu chỉnh đám đông: hãy làm cho nó giống nhau ở mọi nơi. Nếu mọi dung dịch của bạn có cùng một lượng lớn của một muối không tham gia, thì $\gamma$ giống nhau trong dung dịch chuẩn và trong mẫu, và nó triệt tiêu khi so sánh. Vì thế mà một số công thức pha chế đòi một muối trông như chẳng làm gì. Bạn sẽ dùng mẹo này với điện cực ở Chương 12.

::: check chk:act-which-rule
@fig:act-check-rule có ba chất lỏng trên trục lực ion.

1. Với chất lỏng nào bạn được dùng Davies cho các ion có một điện tích?
2. Với chất lỏng nào thì một bảng cho "0,1 mol/L" là một lựa chọn tốt mà không cần hiệu chỉnh gì?
3. Quy tắc Davies cho $\gamma = 1{,}0$ với muối ăn ở khoảng 2 mol/L. Vì sao đó không phải là lí do để nói rằng ở đó các ion không có đám đông?
:::

::: figure fig:act-check-rule {fig=a1-06-check-which-rule width=1}
Cho phần tự kiểm tra. Máu, nước biển và một thứ nước chấm mặn. Giá trị cho nước chấm được tính cho 17 g muối trong 100 mL.
:::
