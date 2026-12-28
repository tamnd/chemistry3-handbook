---
title: Nhiều con đường, một con số
source: content/F3-measurement-and-statistics-for-chemists/13-the-constants/03-many-roads-one-number.md
source_hash: c8052689
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu mọi đồng hồ của bạn đều mua ở một cửa hàng, thì mua thêm một chiếc nữa ở đó chẳng giúp được gì. Các quả cầu cũng vướng phải chuyện ấy. Muốn kiểm tra chúng, ta cần một con đường đến cùng hằng số ấy mà đi suốt đường không gặp một nguyên tử silicon nào.

Có một con đường như thế, và nghe như chuyện đùa. Đó là một cái cân.

## Cái cân biết về ánh sáng {#sec:con-a-balance}

Một vật nặng treo vào một cuộn dây, cuộn dây nằm trong một nam châm, và một dòng điện chạy qua dây. Khi dòng điện vừa đúng, cuộn dây giữ được vật nặng. Thế là một khối lượng được so với điện. Các chuẩn điện ngày nay dựa vào những hiệu ứng của thế giới lượng tử, và trong tất cả chúng đều có một hằng số, hằng số Planck $h$. Làm xong việc, cái cân nói cho ta biết $h$ là bao nhiêu [@andreas2011]. Một cỗ máy như thế gọi là [cân Kibble]{.idx}.

Nhưng chúng ta muốn $N_\mathrm{A}$ chứ không muốn $h$. Ở đây hoá học được vật lí tặng một món quà. *Tích* $N_\mathrm{A}h$ đã được biết từ lâu, và rõ hơn nhiều so với từng hằng số trong hai hằng số ấy. Người ta tìm được nó từ những phép đo khác, trước hết là từ màu ánh sáng của hydrogen. Năm 2015, nó được biết đến 0,7 phần tỉ [@azuma2015]. Vậy ai đo được một trong hai hằng số thì có luôn hằng số kia mà không tốn gì (@fig:con-watt-and-ball).

::: figure fig:con-watt-and-ball {fig=f3-13-watt-and-ball width=1}
Hai con đường đến một cặp hằng số. Hình chỉ cho thấy ý tưởng; một cái cân thật thuộc loại này có riêng một căn phòng.
:::

Hai con đường gần như không có gì chung: bên phải không có tinh thể, không có tia X, không có đồng vị, còn bên trái không có cuộn dây. Chỉ có kilôgam đứng sau cả hai, vì đường nào cũng phải cân một thứ gì đó. Nếu chúng gặp nhau, điều đó nói được nhiều hơn một trăm quả cầu. Chúng có gặp nhau không?

Lúc đầu thì không. Từ năm 1998 trở đi, các quả cầu bằng silicon thường và các cái cân cách nhau 1,2 phần triệu, nhiều hơn hẳn mức mà các độ không đảm bảo cho phép. Người ta nghi khối lượng mol của silicon thường [@andreas2011]. Đó là lí do để bỏ tiền ra làm một tinh thể silicon-28. Có nó, khoảng cách khép lại.

## Bảy giá trị {#sec:con-seven-values}

Chúng ta lấy bảy giá trị của $N_\mathrm{A}$ đã biết vào năm 2017, ba từ quả cầu và bốn từ cân. Chúng ta bỏ ra ngoài một giá trị năm 2011 từ quả cầu. Hai quả cầu của nó đã được đánh bóng và đo lại để có giá trị năm 2015 [@azuma2015]. Cả bảy giống nhau ở sáu chữ số đầu, nên chúng ta chỉ viết phần đứng sau 6,02214. Trong cách viết ngắn này, 0,76 nghĩa là 6,02214076.

::: figure fig:con-seven-values {fig=f3-13-seven-values width=1}
Bảy giá trị của hằng số Avogadro, mỗi giá trị có một độ không đảm bảo đo chuẩn. Màu xanh: từ quả cầu. Màu nâu: từ cân. Dải xám là trung bình theo số phiếu của chúng. Số liệu: [@bartl2017].
:::

Bạn không thể lấy trung bình thường. Giá trị của Pháp có độ không đảm bảo lớn gấp năm lần giá trị của hai quả cầu năm 2017, nên tiếng nói của nó không được nặng ngang nhau. Vì thế mỗi giá trị nhận một số phiếu, như trong câu hỏi ở đầu chương: $w = 1/u^2$. Trung bình có trọng số là tổng của mọi $w\,x$ chia cho tổng số phiếu $w$. Độ không đảm bảo của nó là một chia cho căn bậc hai của tổng số phiếu.

Rồi đến phép kiểm tra của Chương 11 (@def:man-birge). Với mỗi giá trị, hãy lấy khoảng cách từ nó đến trung bình rồi chia cho độ không đảm bảo của chính nó. Nếu các độ không đảm bảo là trung thực, các số này phần lớn ở gần 1. Hãy bình phương chúng rồi cộng lại; tổng này là $\chi^2$. Với bảy giá trị và một trung bình, bạn chờ khoảng $7-1 = 6$. Căn bậc hai của thương giữa con số bạn nhận được và con số bạn chờ là tỉ số Birge $R_\mathrm{B}$. Nó cho biết các độ không đảm bảo trông như nhỏ đi bao nhiêu lần so với mức cần có.

::: example ex:con-seven-values (Gộp bảy giá trị)
Chúng ta coi bảy giá trị như thể chúng không có gì chung. Điều này không đúng đến chữ số cuối, vì các quả cầu dùng chung thiết bị, nhưng để nhìn lần đầu thì đủ. Các giá trị là 0,76(12); 0,84(15); 0,526(70); 1,48(34); 0,953(81); 0,772(55) và 0,52(35). Trung bình của chúng là bao nhiêu, và các độ không đảm bảo có trung thực không?

*Số phiếu.* $1/0{,}12^2 = 69$, và cũng theo cách ấy là 44, 204, 9, 152, 331 và 8. Tất cả có 818 phiếu.

*Trung bình.* Nhân mỗi giá trị với số phiếu của nó, cộng lại, rồi chia cho 818. Ta được 0,752.

*Độ không đảm bảo.* $1/\sqrt{818} = 0{,}035$. Vậy trung bình là 0,752(35), tức 6,022140752(35).

*Phép kiểm tra.* Khoảng cách đến trung bình, mỗi khoảng tính bằng độ không đảm bảo của chính nó, là 0,1; 0,6; $-3{,}2$; 2,1; 2,5; 0,4 và $-0{,}7$. Bình phương của chúng cộng lại được $\chi^2 = 22$, trong khi ta chờ khoảng 6. Tỉ số Birge là
$$ R_\mathrm{B} = \sqrt{\frac{22}{6}} = \qty{1.9}{}. $$

*Nhìn lại.* Trung bình thì tốt, nhưng độ không đảm bảo của nó thì không. Nếu cả bảy đều trung thực, một $\chi^2$ lớn như 22 chỉ xuất hiện khoảng một lần trong một nghìn. Có điều gì đó không nằm trong các bảng thành phần.
:::

::: figure fig:con-how-far-off {fig=f3-13-how-far-off width=0.9}
Bảy giá trị so với trung bình của chúng. Khoảng hai trong ba thanh phải kết thúc bên trong dải xám, và gần như tất cả phải ở trong khoảng $\pm2$. Tính từ số liệu của [@bartl2017].
:::

Đây chính là điều chúng ta để ngỏ ở cuối mục đầu tiên. Các quả cầu năm 2017 thấp hơn 3,2 lần độ không đảm bảo của chúng, còn cái cân mới hơn ở Hoa Kỳ cao hơn 2,5 lần. Nhóm nào cũng có lí lẽ vững cho bảng thành phần của mình. Ít nhất một trong các bảng ấy quá nhỏ, và những con số này không nói là bảng nào.

Bây giờ bạn làm gì? Bạn có thể vứt giá trị nằm xa nhất. Nghe rất hấp dẫn, và đó là việc sai. Bạn sẽ loại một phép đo cẩn thận chỉ vì các phép đo khác không đồng ý với nó, mà lỗi có thể nằm ở những phép đo khác ấy. Cách thường làm thì khác. Cả bảy giữ nguyên chỗ, và mọi độ không đảm bảo được làm lớn lên cùng một số lần, cho đến khi $\chi^2$ vào khoảng phải có. Trung bình không xê dịch. Độ không đảm bảo của nó tăng từ 0,035 lên $1{,}9\times0{,}035 = 0{,}067$. Đó là một cách nói to lên rằng: chúng tôi không biết sai ở đâu.

## Một tấm lưới hằng số {#sec:con-a-net}

Bạn đã thấy $N_\mathrm{A}$ kéo $h$ theo mình. Chuyện không dừng ở đó. Điện tích $e$ của electron đi theo căn bậc hai của $h$, hằng số Faraday là $N_\mathrm{A}e$, và cứ thế. Cho đến năm 2019, không hằng số nào trong số này đứng một mình. Ai sửa một hằng số thì phải dời những hằng số khác. Từ đó đến nay vài hằng số đã được ấn định, nhưng phần còn lại của tấm lưới vẫn căng như trước.

::: figure fig:con-net-of-measurements {fig=f3-13-net-of-measurements width=1 interactive=net-of-measurements}
Một tấm lưới nhỏ. Các quả cầu kéo một vòng tròn sang trái, các cái cân kéo một vòng tròn khác sang trái, và những sợi dây nối không cho phép cả hai. Vì thế các vòng tròn dừng lại ở giữa. Tính từ số liệu của [@bartl2017].
:::

Hãy nhìn @fig:con-net-of-measurements. Các quả cầu muốn một $N_\mathrm{A}$ thấp hơn. Các cái cân muốn một $h$ thấp hơn, nghĩa là một $N_\mathrm{A}$ *cao hơn*. Các vòng tròn chỉ có thể đi cùng nhau, nên chúng dừng ở chỗ các lực kéo cân bằng. Phép đo càng chắc chắn thì kéo càng mạnh. Đây lại là trung bình có trọng số, nhưng bây giờ dành cho nhiều hằng số cùng một lúc.

::: definition def:con-adjustment (Hiệu chỉnh các hằng số) {lean="none: quy trình của một nhóm công tác, không phải một mệnh đề"}
Phép *hiệu chỉnh các hằng số* tìm một bộ giá trị cho nhiều hằng số cùng một lúc. Nó dùng mọi phép đo tốt cùng với độ không đảm bảo của chúng, và mọi phương trình nối các hằng số với nhau. Nó chọn những giá trị làm cho tổng $\chi^2$ của tất cả các phép đo nhỏ nhất có thể.
:::

Một nhóm tên là CODATA làm việc này bốn năm một lần. Lần hiệu chỉnh năm 2022 gộp 133 con số đo được. Lúc đầu $\chi^2$ là 110, trong khi người ta dự đoán khoảng 54. Nhóm đã làm đúng như chúng ta làm với bảy giá trị. Họ làm một số độ không đảm bảo lớn lên, gấp 1,7 và 2,5 lần, và khi ấy $\chi^2$ là 44 [@mohr2025]. Khi chép một hằng số từ bảng, bạn đang chép một vòng tròn của tấm lưới này. Đó cũng là lí do không nên trộn các bảng: hãy lấy mọi hằng số của bạn từ cùng một năm, nếu không các sợi dây nối sẽ không khớp.

## Hằng số không chịu hợp nhau {#sec:con-gravity}

Chuyện lúc nào cũng kết thúc tốt đẹp ư? Có một hằng số nổi tiếng không mắc vào tấm lưới nào. Hằng số hấp dẫn $G$ không nối với hằng số nào khác, nên không ai giúp được nó từ bên cạnh. Ta chỉ có thể đo nó thêm một lần nữa. @fig:con-gravity-disagrees cho thấy mười sáu phép đo như thế.

::: figure fig:con-gravity-disagrees {fig=f3-13-gravity-disagrees width=1}
Mười sáu giá trị của hằng số hấp dẫn, xếp theo năm. Dải màu là giá trị trong bảng cùng với độ không đảm bảo của nó. Số liệu: [@mohr2025, Table XXX].
:::

Nhiều thanh trong số này không chạm nhau. Tỉ số Birge của mười sáu giá trị là 3,6. Nhóm đã làm mọi độ không đảm bảo lớn lên 3,9 lần, để cả giá trị xa nhất cũng nằm trong phạm vi hai lần độ không đảm bảo, rồi mới lấy trung bình: $G$ = \const{G}. Sau hơn hai trăm năm làm việc, chữ số thứ tư vẫn chưa chắc.

Và từ năm 1982 đến nay, các kết quả đã đi về hướng nào? Không lên mà cũng không xuống. Các kết quả mới cách xa nhau y như các kết quả cũ. Vậy cố gắng thêm thì chưa đủ. Có một điều mà không ai đưa vào bảng thành phần đang làm các thanh quá ngắn. Nó nằm trong thiết bị, hay nằm trong chính chúng ta? Mục sau quay lại với Mặt Trời để tìm nó.

::: check chk:many-roads-one-number
1. Một giá trị có độ không đảm bảo 0,05 và một giá trị khác có 0,10. Giá trị thứ nhất có nhiều phiếu gấp mấy lần?
2. Năm giá trị cho $\chi^2 = 4{,}2$. Bạn có lo không?
3. Giả sử năm 2016 có người tìm thấy $h$ cao hơn người ta nghĩ 10 phần tỉ. Khi đó chuyện gì đã xảy ra với $N_\mathrm{A}$?
4. Một quả cầu mới được đo ở cùng phòng thí nghiệm, và nó hợp với quả thứ nhất. Một cái cân mới cũng hợp với quả thứ nhất. Điều nào trong hai điều làm bạn chắc chắn hơn, và vì sao?
:::
