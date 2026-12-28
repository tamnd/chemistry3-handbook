---
title: Cái hộp của bạn đo một màu
source: content/A3-instrumental-analysis/04-build-a-spectrometer/06-your-box-measures.md
source_hash: 901280cc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Không bao giờ mặt trời, không bao giờ tia laser và không bao giờ hình phản chiếu của chúng. Không bằng mắt, không bằng tấm phim và không bằng máy ảnh.**

Một loại màu thực phẩm lấy đi ánh sáng nào trong ánh sáng trắng, và hộp của bạn còn thấy được ít nhất bao nhiêu giọt? Bạn cần cái hộp của @lab:lin-spectroscope, các mẫu trắng của @lab:det-twenty-blanks và chương này. Cuối bài, bạn có bốn con số, mỗi số kèm độ không đảm bảo của nó.

**Hãy viết ra một dự đoán.** Lấy lọ màu thực phẩm bạn có. Phổ sẽ tối nhất ở bước sóng nào? Và theo bạn, cái hộp có thấy được ít giọt hơn so với điện thoại khi không có hộp không?

*Bạn không có tấm phim?* Vậy hãy coi bức ảnh vẽ ở @fig:grt-check-place là cái hộp của bạn. Làm bước 1 và 2 trên giấy, tính bề rộng dải phổ, rồi viết báo cáo. Bạn mất cái vui của căn phòng tối, nhưng học được gần hết phần còn lại.

:::: lab lab:grt-own-spectrometer (Một loại màu thực phẩm lấy đi những màu nào?) {kind=home kit=kitchen,pharmacy,light adult=true materials="diffraction-film 1 piece, food-colour 4 mL, water, safety-glasses 2 pieces, paper 5 pieces, measuring-jug 1 piece, led 1 piece"}

::: safety {}
**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài này trên giấy và tính trước điều sẽ thu được. Nếu bạn làm, bạn là người đầu tiên, và có thể có bước không diễn ra đúng như đã viết.

- **Gọi cho ai:** số cấp cứu và trung tâm chống độc của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi cả hai số vào đây trước khi bắt đầu: ______ và ______. Việc cần làm viết ở @sec:a3-first-aid.
- **Ánh sáng gây hại:** không bao giờ mặt trời, không bao giờ tia laser và không bao giờ hình phản chiếu của chúng. Không bằng mắt, không bằng tấm phim và không bằng máy ảnh. Ánh sáng như thế có thể làm hại mắt bạn suốt đời. Bút chỉ laser phải để ngoài phòng.
- **Sau khi mặt trời lặn:** không ai nhìn qua tấm phim trước lúc mặt trời lặn, để không tia nắng nào lọt được vào hộp. Cái hộp của Tập P1 đã có sẵn tấm phim. Ban ngày, một miếng bìa được dán che lỗ có tấm phim, và không ai nhìn qua hộp.
- **Đèn:** màn hình trắng của máy tính hoặc của một điện thoại thứ hai, hoặc một ngọn đèn phòng dùng LED loại luôn mát, đặt sau giấy trắng. Giấy không chạm vào đèn và không nằm trên đèn. Đèn cách cái khe nửa mét. Không ai nhìn qua tấm phim vào một đèn LED để trần, vào đèn của điện thoại hay vào đèn pin.
- **Không ai mở một ngọn đèn,** và không ai chạm vào đui đèn hay dây điện của nó. Không dùng đèn ống huỳnh quang và không dùng đèn tiết kiệm điện kiểu cũ: khi vỡ, chúng làm thoát ra một thứ hơi kim loại độc. Không dùng nến.
- **Nước và điện:** cốc đứng trong khay. Đèn đứng cao hơn cốc và ở phía bên cạnh, không bao giờ ở ngay trên cốc. Không có phích cắm và dây điện nào trên khay hay cạnh khay. Màn hình và điện thoại chạy bằng pin, không cắm dây.
- **Cắt:** người lớn cắt hộp. Nếu không có tấm phim, đừng cắt một cái đĩa: mảnh vỡ của nó có cạnh sắc như dao.
- **Có hai người, và một người là người lớn.** Không trẻ nào dưới sáu tuổi và không con vật nào ở trong phòng cho đến khi mọi thứ đã được cất. Nước có màu trong cốc trông như đồ uống. Tấm phim và các miếng bìa đều nhỏ, và chúng không phải là đồ chơi.
- **Kính bảo hộ:** cả hai người đều đeo khi nhỏ, rót hay tráng màu thực phẩm. Nếu có giọt bắn vào mắt: rửa ngay bằng nhiều nước chảy, và xem @sec:a3-first-aid.
- **Không uống gì và không ăn gì** ở bàn này. Mỗi cốc có một nhãn ghi "THÍ NGHIỆM, không uống". Ống nhỏ giọt không phải là đồ chơi.
- **Mặc áo cũ:** màu thực phẩm làm bẩn vải và da.
- **Phòng tối** có những thứ dễ vấp. Hãy dọn sàn trước khi tắt đèn, và để một ngọn đèn yếu sáng. Sàn ướt thì trơn. Lau ngay mỗi chỗ nước đổ ra.
- **Vứt bỏ và dọn dẹp:** đổ hết nước có màu xuống bồn rửa rồi xả nước. Giấy bỏ vào thùng rác. Cốc, ca đong và thìa được rửa như bình thường trước khi có ai dùng chúng cho đồ ăn. Màu thực phẩm cất lại chỗ của nó, ngoài tầm tay trẻ nhỏ. Giữ lại cái hộp và tấm phim (@sec:a3-after).
:::

**Bạn cần.** Cái hộp của @lab:lin-spectroscope với tấm phim có 500 khe trong một milimét. Hai hoặc ba cái cốc giống nhau bằng nhựa trong, nhẵn, không in hình, có mặt phẳng nếu tìm được. Một ca đong bằng nhựa có vạch ở nửa lít và vạch ở một lít. Một cái thìa nhựa và một cái khay. Màu thực phẩm trong lọ nhỏ có sẵn ống nhỏ giọt. Giấy trắng, giấy đen, một cây thước, băng dính sẫm màu, nhãn dán, vài quyển sách. Một ngọn đèn như trong khung an toàn. Điện thoại của bạn, và chương trình miễn phí của @lab:noi-twenty-pictures. Hãy dành một tiếng vào ban ngày và hai tiếng buổi tối.

::: figure fig:grt-lab-table {fig=a3-04-lab-box-and-phone width=1}
Mặt bàn nhìn từ bên cạnh. Đèn đứng sau tờ giấy trắng, cách khe nửa mét, cao hơn cốc và lệch sang bên khay. Cốc đứng sát trước khe, và máy ảnh nhìn qua tấm phim ở đầu kia. Không bao giờ mặt trời, không bao giờ tia laser và không bao giờ hình phản chiếu của chúng. Không bằng mắt, không bằng tấm phim và không bằng máy ảnh.
:::

**Ban ngày, khi tấm phim còn được che**

1. **Đo cái hộp.** Dán một miếng bìa che lỗ có tấm phim. Lót giấy đen bên trong hộp và dán kín mọi kẽ hở. Đo chiều dài $L$ từ thang đo đến tấm phim ba lần. Rồi đo cái khe. Gấp những dải của cùng một loại giấy cho đến khi chồng giấy vừa khít khe hở. Một tờ dày khoảng một phần mười milimét. Hãy tự đo, bằng một chồng nhiều tờ. Viết cả hai số ra, kèm độ không đảm bảo.
2. **Tính ba vị trí.** Trong hộp *của bạn*, 450, 550 và 650 nm phải nằm ở đâu? Dùng @eq:grt-scale và đánh dấu ba vị trí ấy lên thang đo bằng bút chì.
3. **Pha nước.** Lấy nước máy vào ca đong đến vạch nửa lít, nhỏ 12 giọt màu thực phẩm vào rồi khuấy. Đây là nước đậm, 24 giọt trong một lít. Giữ lại một cốc, có dán nhãn. Tráng ca đong ba lần. Rồi pha một lít với 4 giọt, giữ lại một cốc, đổ đi một nửa ca, thêm nước cho đủ một lít, và bạn có 2 giọt trong một lít. Cũng giữ lại một cốc nước này. Cốc cuối cùng đựng nước thường.

*Sau khi mặt trời lặn, với tấm phim*

4. **Sắp đặt.** Bỏ miếng bìa che tấm phim ra. Đặt cốc nước thường lên khay, sát trước khe. Dùng thìa thêm hoặc bớt nước cho đến khi mặt nước ngang nửa chiều cao của khe. Như thế nửa dưới của khe nhận ánh sáng đi qua nước, còn nửa trên nhận ánh sáng đi qua phần cốc trống. Đánh dấu chỗ đặt cốc, và đánh dấu mực nước lên thành cốc. Mọi cốc đều được rót đến dấu này.
5. **Một bức ảnh có đủ mọi thứ.** Áp máy ảnh vào tấm phim. Trong ảnh, bạn thấy hai dải màu, dải nọ ở phía trên dải kia, và thang đo (@fig:grt-lab-picture). Độ sáng phải dưới 250. Khoá độ nét và độ sáng nếu điện thoại làm được. Chụp ba tấm ảnh nước thường, và ba tấm ảnh nước đậm ở đúng chỗ ấy.
6. **Hai mươi mẫu trắng.** Chụp hai mươi tấm ảnh nước thường. Giữa hai lần chụp, một người nhấc cốc ra, đặt xuống khay rồi đặt lại đúng dấu. Rồi chụp ba tấm ảnh nước có 2 giọt và ba tấm ảnh nước có 4 giọt trong một lít.
::::

::: figure fig:grt-lab-picture {fig=a3-04-lab-one-picture width=1}
Một bức ảnh chứa những gì, bằng hình vẽ. Thang đo, dải ánh sáng đi phía trên nước, và dải đi qua nước. Hai dải thuộc về cùng một ngọn đèn và cùng một khoảnh khắc. Chỗ tối được tính cho một chất màu mô hình.
:::

*Vì sao có hai dải trong một ảnh?* Điện thoại đổi độ sáng từ ảnh này sang ảnh khác, và đèn cũng có thể đổi. Cả hai dải chịu điều đó như nhau. Vậy dải phía trên chính là chùm sáng thứ hai của cái máy đắt tiền (@sec:noi-two-beams), và bạn có nó nhờ nửa cốc nước.

*Vậy vì sao còn cần một cốc nước thường?* Nước và hai thành cốc bẻ cong ánh sáng và lấy đi một ít. Nước thường cũng làm đúng như thế, nhưng không có màu.

## Tính ra {#sec:grt-lab-work}

**Phổ.** Trong các ảnh của bước 5, hãy đọc mười hai vị trí của thang đo, mỗi vị trí ở cả hai dải. Lấy những ô vuông nhỏ bằng nhau. Với $L = 300$ mm, các vị trí ấy là:

| Bước sóng, nm | 440 | 460 | 480 | 500 | 520 | 540 | 560 | 580 | 600 | 620 | 640 | 660 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Vị trí, mm | 68 | 71 | 74 | 77 | 81 | 84 | 88 | 91 | 94 | 98 | 101 | 105 |

Nếu hộp của bạn có chiều dài khác, hãy tính các vị trí của riêng bạn. Dùng kênh màu nào của chương trình sáng nhất ở vị trí ấy: đỏ, lục hoặc lam.

- Đổi mỗi giá trị ra một phần ánh sáng bằng đường cong của điện thoại bạn ở Chương 1.
- Chia dải dưới cho dải trên, trong cùng một ảnh và ở cùng một vị trí.
- Chia kết quả cho cùng tỉ số ấy của nước thường. Đây là phần ánh sáng mà chất màu cho đi qua, $T$.
- Độ hấp thụ là $A = -\log_{10} T$. Lấy trung bình của ba ảnh. Vẽ nó vào @fig:grt-lab-graph.

::: figure fig:grt-lab-graph {fig=a3-04-lab-absorbance-of-a-colour width=1}
Mười hai điểm của bạn vẽ vào đây. Đường cong mờ là một chất màu mô hình do tính toán, không phải màu thực phẩm của bạn.
:::

**Con số thứ nhất** là bước sóng ở đỉnh ngọn đồi. Hãy vẽ bằng tay một đường cong trơn qua các điểm rồi đọc đỉnh. Độ không đảm bảo của nó có hai phần: thang đo, khoảng 7 nm nếu bạn chưa kiểm tra tấm phim (@ex:grt-own-error), và chính cái đỉnh, mà trên một ngọn đồi rộng bạn chỉ tìm được đến 10 nm hay cỡ đó. Hãy cộng các bình phương.

**Con số thứ hai** là bề rộng dải phổ của khe: bề rộng khe tính bằng milimét nhân với số nanômét ứng với một milimét ở chỗ đỉnh của bạn. Với 0,5 mm ở 500 nm, nó là $0{,}5 \times 6{,}1 = 3{,}0$ nm. Độ không đảm bảo là của cái khe. Nếu bạn biết bề rộng khe đến 0,1 mm thì nó là 0,6 nm.

**Con số thứ ba** là độ phân tán của hai mươi mẫu trắng. Hãy đến chỗ cái đỉnh của bạn. Trong mỗi ảnh của hai mươi ảnh, chia dải dưới cho dải trên, rồi chia tất cả cho trung bình của chúng. Độ lệch chuẩn, tính bằng phần trăm, là $s_\mathrm{B}$. Với hai mươi mẫu trắng, độ không đảm bảo của nó bằng khoảng một phần sáu của nó.

**Con số thứ tư** là số giọt ít nhất trong một lít. Lấy phần ánh sáng bị thiếu với 2 và với 4 giọt trong một lít, tính bằng phần trăm, và vẽ một đường thẳng qua điểm 0 và hai điểm này. Độ dốc của nó là $b_1$. Giới hạn là $3{,}46\,s_\mathrm{B}/b_1$, như ở @sec:det-lab-work.

::: figure fig:grt-lab-report {fig=a3-04-lab-four-numbers width=1}
Bản báo cáo. Bốn con số, mỗi số có dấu ±, và một câu nói điều bạn đã không kiểm tra. Cái hộp và điện thoại đều có tên, để người khác làm lại được.
:::

## So sánh {#sec:grt-lab-compare}

Chưa ai làm bài này, nên chúng tôi không thể nói với bạn thế nào là bình thường. Dưới đây là điều các phép tính nói. **Không con số nào ở đây được đo thật.**

| Con số | Với một cái hộp có $L = 300$ mm và khe 0,5 mm |
| --- | --- |
| Đỉnh ngọn đồi | tuỳ loại màu của bạn; độ không đảm bảo khoảng 12 nm |
| Bề rộng dải phổ | 3,0 ± 0,6 nm |
| Độ phân tán của mẫu trắng | có lẽ 1 đến 3 phần trăm, vì ánh sáng sau khe yếu |
| Lượng nhỏ nhất | 0,8 đến 2,3 giọt trong một lít, nếu một giọt lấy đi 4,5 phần trăm ánh sáng |

*Đỉnh nằm ở mép phổ của bạn?* Một loại màu vàng lấy đi màu lam và màu tím, và ngọn đồi có thể còn đi tiếp ở chỗ mà đèn của bạn không có ánh sáng. Khi ấy hãy viết "ở 440 nm hoặc thấp hơn". Đó là một kết quả đúng.

*Ngọn đồi có đỉnh phẳng?* Hãy nhớ đến cái trần. Đặt vào một cốc có nhiều màu hơn hẳn, 40 giọt trong một cốc, và tìm ánh sáng lạc của hộp như ở @sec:grt-find-stray. Nếu trần ở 1,0 thì không ngọn đồi nào cao hơn được.

*Độ phân tán lớn hơn ở Chương 3?* Cái khe cho ít ánh sáng đi qua hơn nhiều so với một cửa sổ mở. Bạn đã trả bằng ánh sáng để biết bước sóng. Đổi lại, ở đỉnh ngọn đồi một giọt lấy đi nhiều hơn so với trong cả một kênh đỏ, lục hay lam. Bên nào thắng? Hãy so giới hạn của bạn với giới hạn ở @lab:det-twenty-blanks. Chúng tôi không biết câu trả lời.

*Bạn có kiểm tra được thang đo không?* Chỉ bằng một vạch mà bạn biết (@sec:grt-known-line). Nếu từ trong phòng bạn nhìn thấy một ngọn đèn đường kiểu cũ có một vạch vàng hẹp, qua cửa sổ đóng kín, nó cho bạn khoảng cách khe của tấm phim.

## Thay đổi một điều {#sec:grt-lab-change}

- *Cái khe:* khép nó còn một nửa. Đỉnh ngọn đồi, độ phân tán và giới hạn của bạn thay đổi thế nào? Hãy dự đoán cả ba trước.
- *Bóng tối:* lấy giấy đen ra khỏi hộp rồi đo lại nước đậm.
- *Hai màu:* trộn màu thực phẩm lam và vàng thành lục. Bạn có tìm thấy hai ngọn đồi không?

Hãy viết dưới bản báo cáo một câu bắt đầu bằng "Tôi đã không kiểm tra". Câu ấy là một phần của kết quả, và có nó thì mỗi con số trong bốn con số đáng giá hơn.
