---
title: Một nửa trong một trăm bốn mươi ngày
source: content/P10-nuclear-and-radiochemistry/01-the-fogged-plate/05-half-in-a-hundred-and-forty-days.md
source_hash: 1abb2e07
translator: agent:vi-2026-12
reviewed_by: ""
---

Radium (rađi) rất chung thuỷ. Năm này qua năm khác, muối của nó cho cùng một số đọc. Polonium (poloni) thì không. Ai đo nó vào mùa xuân thì đến mùa thu thấy ít hơn. Với các nhà hoá học, đó là chuyện phiền, còn với ta thì là một món quà: ở đây ta xem được một chiếc đồng hồ chạy.

## Polonium phai dần {#sec:fog-polonium-fades}

Marie Curie nêu con số ấy trong bài giảng năm 1911. Polonium mất đi một nửa trong 140 ngày [@curielecture1911]. Một nửa của cái gì? Của những gì đang có vào lúc bạn bắt đầu nhìn.

::: figure fig:fog-polonium {fig=p10-01-polonium-fades width=1 interactive=polonium-fades}
Phần polonium-210 còn lại. Sau mỗi chu kì bán rã thì còn một nửa của những gì có trước đó. Vòng tròn nằm ở 140 ngày của bài giảng. Đường cong là một mô hình với chu kì bán rã trong một bảng ngày nay, 138,376 ngày.
:::

Hãy nhìn các bậc. 100; 50; 25; 12,5: chúng nhỏ dần, và không bao giờ bằng không. Ở mỗi bậc mất đi cùng một *phần*, chứ không phải cùng một lượng. Bạn biết điều này từ hoá học. Đó là một phản ứng bậc một với chu kì bán huỷ $t_{1/2}$ của nó (@def:fas-half-life). Ở đó, một ngày ấm làm nó thay đổi. Ở đây thì không gì làm được. Vậy tất cả những gì ta cần là một công thức, với một con số cho mỗi nuclit:

$$\frac{N}{N_0} = \left(\frac{1}{2}\right)^{t/t_{1/2}}$$ {#eq:fog-share-left}

$N_0$ là số nguyên tử lúc đầu và $N$ là số nguyên tử sau thời gian $t$. Số mũ là số chu kì bán rã đã trôi qua, và nó không cần phải là số nguyên. Vì sao cả một đám nguyên tử giữ đúng quy tắc này, trong khi không nguyên tử riêng lẻ nào biết đến nó, thì @sec:dec-many-atoms kể, và Chương 3 kể bằng toán học.

::: example ex:fog-polonium (140 ngày có đúng không?)
Hãy lấy chu kì bán rã đo được ngày nay, 138,376 ngày. Sau 140 ngày của bài giảng thì còn lại bao nhiêu polonium?

$$\frac{t}{t_{1/2}} = \frac{140}{\qty{138.376}{}} = \qty{1.0117}{}, \qquad \frac{N}{N_0} = \left(\frac{1}{2}\right)^{\qty{1.0117}{}} = \qty{0.496}{}.$$

Vậy còn lại 49,6 phần trăm, ở chỗ bà nói 50. Con số năm 1911 đúng đến khoảng một phần trăm.

*Kiểm tra:* 140 ngày dài hơn một chu kì bán rã một chút, nên phải còn lại ít hơn một nửa một chút.
:::

Quy tắc này cũng đúng với mùa Giáng Sinh ở @sec:fog-a-christmas. Phần mạnh giảm một nửa trong khoảng bốn ngày, và nó đứng đó ba tuần. Như vậy là hơn năm chu kì bán rã một chút, và $(1/2)^{5{,}25} = 0{,}026$. Không lạ gì khi họ gần như không tìm thấy gì.

## Bốn con số cho bốn nuclit {#sec:fog-four-nuclides}

Chương này cần bốn loại nguyên tử. Đây là những gì người ta biết về chúng. Các con số được cho sẵn, và chúng tôi xin bạn cứ nhận chúng như thế. Chương 3 cho thấy làm sao có được một chu kì bán rã hàng tỉ năm mà không phải đợi.

| Nuclit | Chu kì bán rã | Số phân rã mỗi giây trong 1 g | Năng lượng của riêng bước ấy |
| :--- | ---: | ---: | ---: |
| uranium-238 (urani) | $4{,}468\times 10^{9}$ năm | $1{,}24\times 10^{4}$ | 4,27 MeV |
| thorium-232 (thori) | $1{,}40\times 10^{10}$ năm | $4{,}07\times 10^{3}$ | 4,08 MeV |
| radium-226 | 1600 năm | $3{,}66\times 10^{10}$ | 4,87 MeV |
| polonium-210 | 138,376 ngày | $1{,}66\times 10^{14}$ | 5,41 MeV |

: Bốn nuclit. Các chu kì bán rã và năng lượng lấy từ dịch vụ dữ liệu của Cơ quan Năng lượng Nguyên tử Quốc tế [@iaealivechart2026]. Cột thứ ba được tính từ chu kì bán rã và khối lượng của nguyên tử.

Số phân rã mỗi giây được viết là $\mathcal{A}$, và đơn vị của nó là becquerel: 1 Bq là một phân rã trong một giây. Đây mới là số đếm mà dòng điện ở @sec:fog-air-that-conducts chỉ có thể gợi ra.

Hãy đọc bảng từ trên xuống. Chu kì bán rã càng ngắn thì càng nhiều phân rã. Thorium có chu kì dài nhất và yếu nhất, polonium có chu kì ngắn nhất và mạnh nhất. Phải như thế thôi. Một cái kho cạn nhanh thì mỗi giây có nhiều thứ đi ra.

*Vì sao vẫn còn radium?* Trái Đất già hơn 1600 năm rất nhiều. Toàn bộ radium của những ngày đầu đã hết. Nhưng uranium suốt ngày đêm tạo ra radium mới, và trong một tảng đá già, nó được tạo ra nhanh đúng bằng nó phân rã. Vì thế lượng radium đi theo lượng uranium, và mỗi giây hai loại có cùng số nguyên tử phân rã. Đó là điều chúng ta đã dùng ở @ex:fog-a-few-decigrams, và Chương 3 kể trọn vẹn.

::: example ex:fog-five-million (Năm triệu lần?)
Bài giảng năm 1911 nói rằng các muối radium rắn phóng xạ mạnh gấp khoảng 5 triệu lần cùng trọng lượng uranium [@curielecture1911]. Bảng trên có đồng ý không?

*Chỉ tính bước đầu.* $3{,}66\times 10^{10} / 1{,}24\times 10^{4} = 2{,}9\times 10^{6}$, tức là 2,9 triệu.

*Tính những gì có trong lọ.* Một thứ muối radium đã được một tháng tuổi và đậy thật kín thì giữ cả các nuclit con. Khi ấy, bốn phân rã alpha đi với mỗi phân rã của radium. Uranium cũ thì đi cùng uranium-234, và như thế là hai. Vậy tỉ số các hạt alpha là $2{,}9\times 4/2 = 5{,}9$ triệu.

*So sánh:* 2,9; 5 và 5,9. Con số của bài giảng nằm giữa hai con số của chúng tôi. Ta không được nói gì hơn. Cách đếm thứ hai là của chúng tôi, và bà không đếm các hạt alpha. Bà đo một dòng điện, và bốn hạt alpha ấy không tạo ra cùng một số ion.
:::

Hãy nhớ kiểu so sánh này. *Phóng xạ mạnh gấp một triệu lần* không phải là một câu trọn vẹn. Phải nói: gấp của cái gì, với cùng khối lượng hay cùng số nguyên tử, và có tính các nuclit con hay không.

## Một cái thang chu kì bán rã {#sec:fog-ladder}

::: figure fig:fog-ladder {fig=p10-01-ladder-of-half-lives width=1}
Bảy chu kì bán rã trên một thang luỹ thừa của mười, từ polonium-214 đến thorium-232. Bốn đường mảnh giúp bạn nhận ra mình ở đâu: một giây, một ngày, một đời người và tuổi của Trái Đất.
:::

Polonium-214 có chu kì bán rã 0,16 mili giây, thorium-232 thì 14 tỉ năm. Cái này gấp $2{,}7\times 10^{21}$ lần cái kia. Trong bộ sách này, bạn chưa gặp tính chất nào khác của vật chất trải rộng đến thế. Vậy mà cả hai là cùng một việc: một hạt alpha rời đi. Cái gì làm một bên phải đợi lâu như vậy là câu hỏi của Chương 2.

Hãy nhìn hai loại polonium. Chúng có cùng số proton và cùng một hoá học. Chúng khác nhau bốn neutron, còn chu kì bán rã thì khác nhau $7\times 10^{10}$ lần. Vậy tên của nguyên tố không cho bạn biết chu kì bán rã. Bạn cần cả số khối nữa.

## Ấm suốt ngày đêm {#sec:fog-warm-all-day}

Năm 1903, Pierre Curie và Albert Laborde thấy rằng một thứ muối radium lúc nào cũng ấm hơn căn phòng, 1,5 độ trong bình của họ [@curie1904, page 64]. Không có gì cháy, không có gì hao đi mà cái cân nhận ra được, và cứ như thế ngày này qua ngày khác. Điều đó làm người ta choáng váng hơn mọi thứ tia. Cuối năm ấy, Becquerel nói rằng nguồn của năng lượng này là một câu đố [@nobelbecquerel1903].

Bây giờ là câu trả lời cho điều bạn đã đoán lúc đầu.

::: example ex:fog-heat-of-radium (Một tách trà)
Một gam radium có $3{,}66\times 10^{10}$ phân rã trong mỗi giây, và mỗi phân rã cho 4,87 MeV. Một MeV là $1{,}602\times 10^{-13}$ J. Trong một ngày, nó làm 200 g trà ấm lên bao nhiêu, nếu không mất chút nhiệt nào?

$$P = \qty{3.66e10}{}\ \text{s}^{-1}\times \qty{4.87}{}\times \qty{1.602e-13}{}\ \text{J} = \qty{0.0285}{}\ \text{W}$$

Một ngày có 86 400 s, nên ta được 2470 J. Mỗi gam nước ấm lên một độ thì cần 4,18 J:

$$\Delta T = \frac{\qty{2470}{}}{200\times \qty{4.18}{}} = \qty{3.0}{}\ \text{độ}.$$

Vậy đó là điều đoán thứ nhất: vài độ. Với một tách trà thật, bạn sẽ không nhận ra gì, vì trà nóng mất chừng ấy nhiệt chỉ trong vài phút.

*Kiểm tra:* cũng công suất ấy là 25 calo trong một giờ. Bài giảng năm 1911 có 118 [@curielecture1911]. Như thế là gần gấp năm lần. Lại là các nuclit con. Ba bước alpha tiếp theo cho 5,59; 6,11 và 7,83 MeV, và cả bốn cộng lại cho 0,143 W hay 123 calo trong một giờ. Với một phép đo của năm 1911 thì như vậy là sát.
:::

::: figure fig:fog-warm {fig=p10-01-warm-all-day width=1}
Nhiệt mà một gam radium đã toả ra, chỉ tính bước của riêng nó. Đường nét đứt là toàn bộ nhiệt trong một viên nến nhỏ, 570 kJ theo ước lượng của P2. Sau 231 ngày, radium đã cho được chừng ấy, và nó vẫn tiếp tục.
:::

Một que diêm cho khoảng 1,9 kJ (@exr:hea-candle-match), nên mỗi ngày một gam radium cho bằng một que diêm và một phần ba que nữa. Viên nến nhỏ mạnh hơn nhiều: 40 W so với 0,03 W. Nhưng sau bốn giờ thì viên nến hết sáp. Radium cần 1600 năm cho nửa đầu tiên. Cộng tất cả lại, một gam cho $2{,}1\times 10^{9}$ J bằng bước đầu của nó, gấp hơn 40 000 lần một gam sáp.

Vậy một phân rã là một ngọn lửa yếu ớt và một cái kho khổng lồ. Điều này cũng cho bạn biết năng lượng ấy không thể đến từ đâu: không liên kết hoá học nào có nổi một phần trăm nghìn của nó. Nó đến từ hạt nhân, và Chương 2 đem cân nó.

::: check chk:fog-half-of-what
@fig:fog-check-half cho thấy độ phóng xạ của một mẫu tự nghĩ ra. Số đọc đầu tiên là của ngày 2.

1. Chu kì bán rã là bao nhiêu?
2. Ngày nào thì số đọc là 90?
3. Một người bạn tìm cái ngày mà đường cong ở mức 50, "vì chu kì bán rã nghĩa là 50 phần trăm". Sai ở đâu?
4. Bạn bắt đầu đọc từ ngày 5 chứ không phải từ ngày 2. Bạn có được một chu kì bán rã khác không?

::: figure fig:fog-check-half {fig=p10-01-check-half-of-what width=1}
Độ phóng xạ theo thời gian, dành cho phần tự kiểm tra. Mẫu và các con số của nó là tự nghĩ ra.
:::
:::

Bây giờ bạn đọc được chu kì bán rã từ một đường cong và nói được nó có nghĩa gì với một gam. Có một điều chúng ta đã lặng lẽ bỏ qua. Những con người ấy cầm các lọ thuỷ tinh này trong tay.
