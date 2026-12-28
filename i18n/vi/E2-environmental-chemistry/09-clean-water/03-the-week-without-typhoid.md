---
title: Tuần lễ không có thương hàn
source: content/E2-environmental-chemistry/09-clean-water/03-the-week-without-typhoid.md
source_hash: f1fa1661
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đường đi xuống {#sec:tap-falls}

Thương hàn đến từ một loại vi khuẩn sống trong cơ thể người. Nó rời người bệnh cùng với chất thải, và vào những năm quanh 1900, nước thải của một thành phố là nước uống của thành phố kế tiếp ở dưới hạ lưu. Ở Cincinnati, bên sông Ohio, trong một năm trung bình giữa 1889 và 1907, cứ 100 000 người thì 43 người chết vì nó. Rồi đường đồ thị đi xuống (@fig:tap-typhoid-falls).

::: figure fig:tap-typhoid-falls {fig=e2-09-typhoid-falls width=1}
Số người chết vì thương hàn mỗi năm trên 100 000 người, ở Cincinnati, nơi uống nước một con sông lớn, và ở New York, nơi uống nước hồ trên vùng đồi. Các chấm: đã đếm. Vạch đứt: năm mà bài báo ghi là bước đầu tiên để có nước sạch hơn. Số liệu: [@phillips2020; @vanderslott2019], CC BY 4.0. Chúng tôi chia số người chết mỗi năm cho số dân, mà số dân cũng chỉ là ước lượng giữa hai lần điều tra.
:::

Hãy đọc hình này với ba câu hỏi.

*Cái gì đã giảm?* Năm 1906 là 61,6 người chết trên 100 000 người, năm 1908 là 15,6, và năm 1910 là 7,5. Trung bình của các năm từ 1909 đến 1918 là 7,2. Như thế là một phần sáu của trung bình trước đó.

*Người ta đã làm gì?* Cincinnati xây một nhà máy để lắng và lọc nước sông, và cho thêm chlorine. Bước đầu tiên trong các bước này ghi năm 1908.

*New York nói gì?* Cũng trong thời kì ấy, ở đó có 17 người chết trong một năm trung bình, từ rất lâu trước khi có chlorine. Nước của nó đến từ vùng đồi ít người ở. Bộ lọc tốt nhất là một con sông mà trước bạn chưa ai dùng.

Không có ngày nào là ngày thương hàn chấm dứt. Thay vào đó, hãy nhìn các tuần. Năm 1906 ở Cincinnati, chỉ 2 trong 52 tuần trôi qua mà không có ai chết vì nó. Năm 1908 là 18 tuần, năm 1915 là 29, năm 1923 là 42, và năm 1931 là 50 [@phillips2020]. Một tuần lễ không có thương hàn lúc đầu là chuyện hiếm, và về cuối là chuyện thường. Không tiếng chuông nào ngân lên để báo tin ấy.

## Dạng mạnh và dạng yếu {#sec:tap-hocl}

Cát giữ được phần lớn mầm bệnh, nhưng không phải tất cả. Với phần còn lại, nhà máy cho thêm chlorine. Trong nước, nó không còn là chlorine nữa. Trong nước sạch, gần như toàn bộ biến thành chloride và *hypochlorous acid*, HOCl. Việc này xảy ra thế nào thì có trong Tập I1 (@sec:hal-in-the-water). Với chúng ta, chỉ một điều là quan trọng. HOCl là một acid yếu, và ở pH của nước máy, nó chia việc với ion của mình:
$$ \ce{HOCl + H2O <=> H3O+ + OCl-}, \qquad \mathrm{p}K_\mathrm{a} = \qty{7.55}{}. $$ {#eq:tap-hocl}
Giá trị này dành cho 25 °C, lấy từ bảng của Wagman và các cộng sự [@wagman1982].

::: figure fig:tap-hocl-model {fig=e2-09-hocl-model width=1}
Hypochlorous acid và ion của nó. Acid không có điện tích và vào được bên trong mầm bệnh. Ion có điện tích, và mầm bệnh ngăn nó ở ngoài tốt hơn. Hình dạng của acid là số đo được [@cccbdbhocl2022]. Chúng tôi vẽ ion với cùng khoảng cách giữa hai nguyên tử.
:::

Hai dạng không giỏi như nhau. Acid là một phân tử nhỏ không có điện tích, hơi giống nước. Nó qua được lớp vỏ của mầm bệnh. Ion có điện tích âm và thường phải ở lại bên ngoài (@sec:mvl-charge). Vì vậy acid là dạng mạnh [@dwichlorine2026]. Vào bên trong, nó lấy electron ở nhiều chỗ cùng một lúc: từ protein, từ lưu huỳnh trong protein, từ những phân tử chuyên chở năng lượng [@wikipediahypochlorousacid2026]. Mầm bệnh có thể sửa một loại hư hại. Nó không thể sửa mọi thứ cùng lúc.

::: example ex:tap-hocl (Bao nhiêu ở dạng mạnh?)
Nước của một nhà máy có pH 7,0. Bao nhiêu phần chlorine là HOCl? Và ở pH 8,0 thì bao nhiêu?

Trước hết hãy đoán: một bậc trên thang pH là nhỏ, vậy có lẽ ít đi một chút.

Phép tính. Theo @eq:buf-ratio, tỉ số của ion với acid là $10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}$. Phần của acid là
$$ x = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}}. $$ {#eq:tap-share}
Ở pH 7,0, tỉ số là $10^{-0{,}55} = 0{,}28$, và $x = 1/1{,}28 = 0{,}78$. Ở pH 8,0, tỉ số là $10^{0{,}45} = 2{,}8$, và $x = 1/3{,}8 = 0{,}26$.

*Điều này có nghĩa là:* nhà máy cho vào cùng một lượng chlorine, mà ở pH 8 chỉ một phần ba so với trước là ở dạng mạnh. Không ai thấy được điều này trong con số "mg chlorine trong một lít". Bạn phải đọc cả pH ở bên cạnh.
:::

::: figure fig:tap-hocl-against-ph {fig=e2-09-hocl-against-ph width=1}
Phần của HOCl và của ion của nó theo pH. Dải màu là khoảng pH của nước máy ở Rennes trong năm 2025, từ 7,3 đến 8,3. Các đường được tính bằng @eq:tap-share, còn dải màu là số đo được [@hubeau2026].
:::

Bây giờ hãy nhìn dải màu trong @fig:tap-hocl-against-ph. Thành phố Rennes ở miền tây nước Pháp đã công bố từng mẫu nước máy của mình trong năm 2025, và chúng ta sẽ còn quay lại đó. Nước ở đó có pH từ 7,3 đến 8,3. Từ đầu này đến đầu kia của dải, dạng mạnh giảm từ 64 xuống 15 phần trăm. Nước có pH cao hơn thì hiền với đường ống hơn, vì nó hoà tan ít chì từ ống hơn [@wikipediawaterpurification2026]. Vậy nhà máy không thể chọn pH mà chỉ nghĩ đến chlorine. Nó phải cho hỗn hợp yếu hơn nhiều thời gian hơn.

## Thời gian và liều lượng {#sec:tap-time}

Mầm bệnh không chết ngay lúc gặp chlorine. Năm 1908, Harriette Chick tìm ra một định luật cho việc này, và đó là một định luật bạn đã biết [@wikipediaharriettechick2026]. Trong mỗi phút, cùng một phần của số mầm bệnh còn lại mất mạng. Đây là một phản ứng bậc nhất (@eq:fas-first-order). Nếu sau một quãng thời gian 90 phần trăm đã hết, thì sau hai quãng là 99 phần trăm, và sau ba quãng là 99,9 phần trăm.

Vậy thời gian có ích. Nồng độ cao hơn cũng có ích, và với nhiều mầm bệnh thì chỉ tích của hai thứ là đáng kể, miligam trong một lít nhân với phút. Nhưng các mầm bệnh khác nhau, và chúng khác nhau đến hàng luỹ thừa của mười.

::: figure fig:tap-time-and-dose {fig=e2-09-time-and-dose width=1}
Bên trái: định luật của Chick. Sau mỗi quãng thời gian còn lại một phần mười. Tính ra, với một đơn vị thời gian tự nghĩ ra. Bên phải: cần bao nhiêu để chặn 90 phần trăm mầm bệnh *Cryptosporidium* trong phòng thí nghiệm, tính bằng nồng độ nhân với phút. Mỗi bậc của thang là mười lần. Số liệu: [@korich1990]. Đây là một phép đo cho các nhà máy, không phải một quy tắc cho gia đình.
:::

Bên phải của @fig:tap-time-and-dose cho thấy giới hạn của chlorine. *Cryptosporidium* là một kí sinh trùng đi lại trong một cái vỏ. Năm 1990, một phòng thí nghiệm đo xem thứ gì chặn được nó. Ozone cần 5 đơn vị nồng độ nhân phút, còn chlorine cần khoảng 7200. Các tác giả viết rằng, có lẽ chỉ trừ ozone, không nên nghĩ rằng riêng việc khử trùng sẽ chặn được nó trong nước uống [@korich1990].

Ba năm sau, cả một thành phố học được điều này. Tháng 3 năm 1993, một trong hai nhà máy nước của Milwaukee, bên hồ Michigan, để lọt qua bộ lọc nhiều hạt hơn trước. Độ đục của nước tăng dần suốt hai tuần. Kí sinh trùng đi lọt cùng với các hạt. Từ một cuộc điều tra qua điện thoại, các tác giả ước lượng rằng 403 000 người đã bị tiêu chảy vì nó [@mackenzie1994]. Trước cái vỏ ấy, chlorine không làm được bao nhiêu. Muối và cát phải giữ nó lại, và ở đó chúng đã không giữ được.

Bạn có thấy vì sao một nhà máy nước là một dãy cửa không? Việc bước này không làm được thì bước khác làm được. Vi khuẩn thương hàn gục trước chlorine. Kí sinh trùng có vỏ thì phải do bông cặn và cát bắt lại.

## Một thứ để đi đường {#sec:tap-residual}

Vì sao còn thêm chlorine khi cát và bể lắng đã làm xong việc? Có một lí do thứ hai, và nó nằm ở phía sau nhà máy. Bây giờ nước chảy nhiều giờ hoặc nhiều ngày qua nhiều kilômét đường ống. Ống có những chỗ nối, và trên thành ống có một lớp vi khuẩn mỏng đang sống. Một ngọn đèn tử ngoại trong nhà máy cũng chặn mầm bệnh, và chặn tốt. Nhưng ánh sáng ở lại trong nhà máy. Nó không để lại gì trong nước [@wikipediawaterpurification2026]. Một chút chlorine thì đi cùng đến ngôi nhà cuối cùng.

Trên đường đi, nó ít dần. Nó lấy electron của lớp vi khuẩn, của sắt trong ống và của phần chất nâu còn sót. Ở Rennes, một nửa số mẫu của năm 2025 có hơn 0,19 mg chlorine tự do trong một lít, và một nửa có ít hơn. Mẫu cao nhất có 0,55 mg, và ở vài mẫu người ta không tìm thấy chút nào [@hubeau2026]. Vậy một số 0 ở vòi nước không nhất thiết nghĩa là chưa ai cho chlorine vào. Có thể chlorine đã dùng hết trên đường.

Có người ngửi thấy mùi của nó khi rót nước vào cốc. Có thể bạn nói: "trong nước của tôi có chlorine, chắc có gì không ổn". Hãy lật ngược câu ấy lại. Mùi ấy nói rằng đã có người nghĩ đến đường ống.

**Đây là việc của nhà máy nước.** Ở đó người ta đo suốt ngày, và họ biết trong nước của mình có gì. Không dòng nào của chương này nói cách xử lí nước ở nhà, và không dòng nào nói phải cho thêm bao nhiêu của bất cứ thứ gì. Trong nhà, chlorine có mặt dưới dạng một chai thuốc tẩy. Nó không bao giờ được gặp acid hay một chất tẩy rửa khác (@sec:scl-rule, @sec:lau-other-bleach). Khi có tình huống khẩn cấp, hãy làm theo lời khuyên chính thức ở nơi bạn sống. Ở Anh và xứ Wales chẳng hạn, cơ quan thanh tra giải thích trên một trang phải làm gì khi có thông báo phải đun sôi nước [@dwiboil2026].

## Nước sạch, hay một điều gì khác? {#sec:tap-something-else}

Hãy trở lại với đường đi xuống. Năm 1908, Cincinnati cho nhà máy nước của mình chạy, và năm 1910 có ít đám tang hơn. Vậy nước sạch đã cứu những người ấy. Điều đó đã được chứng minh chưa?

Một đường đồ thị thì chưa. Trong cùng những năm ấy, một điều khác có thể đã thay đổi, và quả thật nhiều điều đã thay đổi (@fig:tap-something-else). Muốn biết, bạn cần nhiều thành phố đã đi các bước của mình vào những năm khác nhau. Rồi bạn hỏi xem mỗi đường có đi xuống sau ngày *của chính nó* không.

::: figure fig:tap-something-else {fig=e2-09-clean-water-or-something-else width=1}
Điều gì có thể làm đường đồ thị đi xuống. Các mũi tên đi từ một nguyên nhân đến số người chết. Một số nguyên nhân đến cùng nhà máy nước, số khác thì không có nhà máy cũng đến [@phillips2020]. Hình vẽ của câu hỏi, không phải một kết quả.
:::

Hai nhóm nhà kinh tế đã làm việc này cho các thành phố lớn của Hoa Kỳ, và họ đi đến hai câu trả lời khác nhau.

David Cutler và Grant Miller lấy các thành phố lớn và những thập niên đầu của thế kỉ. Họ thấy rằng bộ lọc và chlorine giải thích gần một nửa mức giảm của *mọi* ca tử vong ở các thành phố này, và ba phần tư mức giảm ở trẻ dưới một tuổi [@cutler2005]. Con số ấy lớn, và nhiều người đã dẫn lại.

Năm 2022, Mark Anderson, Kerwin Charles và Daniel Rees làm lại phép tính, với 25 thành phố từ 1900 đến 1940. Họ thấy rằng một bộ lọc làm số trẻ chết dưới một tuổi giảm 11 đến 12 phần trăm. Trong những bước khác mà họ nghiên cứu, không bước nào có vẻ đã góp thêm vào mức giảm của số người chết, và chlorine cũng nằm trong số đó [@anderson2022].

Hai nhóm *đồng ý* với nhau ở điều gì? Ở chỗ bộ lọc đã cứu trẻ nhỏ. Họ tranh cãi về chuyện cứu được bao nhiêu, và còn lại bao nhiêu cho chlorine. Riêng về thương hàn, bài báo cho chúng ta số liệu thấy một hướng rõ ràng: thành phố nào càng chi nhiều cho nước và cống thì ở đó thương hàn càng ít lan [@phillips2020].

Hãy để riêng hai câu hỏi. "Chlorine có chặn được một mầm bệnh không, và nhanh đến đâu?" là câu hỏi cho một phòng thí nghiệm, và ở đó mỗi mầm bệnh có một câu trả lời. "Trong số những người được cứu từ 1900 đến 1940, bao nhiêu người được nước cứu?" là câu hỏi cho một nhà thống kê. Câu ấy còn để ngỏ.

::: check chk:tap-chlorine
@fig:tap-check-chlorine vẽ hai nhà máy có cùng lượng chlorine trong mỗi lít.

1. Nhà máy nào có nhiều dạng mạnh hơn, nhà máy có pH 7 hay nhà máy có pH 8? Nhiều hơn mấy lần?
2. Nhà máy kia có thể làm gì, nếu nó muốn giữ pH của mình?
3. Mười phút chặn 90 phần trăm một mầm bệnh. Mầm bệnh ấy theo định luật của Chick. Sau nửa giờ, bao nhiêu phần trăm bị chặn?
4. Một thành phố có một ngọn đèn tử ngoại hoàn hảo, và không có chlorine. Bạn hỏi gì về đường ống của nó?
:::

::: figure fig:tap-check-chlorine {fig=e2-09-check-chlorine width=1}
Dùng cho @chk:tap-chlorine. Hai nhà máy, cùng lượng chlorine, và hai giá trị pH. Nhà máy tự nghĩ ra. Các phần của mỗi dạng được bỏ trống.
:::
