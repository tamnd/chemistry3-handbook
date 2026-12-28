---
title: Bể nhỏ, bể lớn
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/05-small-tank-large-tank.md
source_hash: e9903a38
translator: agent:vi-2026-12
reviewed_by: ""
---

Một công thức chạy tốt trong cái bình trên bàn. Bây giờ có người dựng đúng cái bình ấy, rộng gấp mười và cao gấp mười. Chỉnh cánh khuấy thế nào thì gọi là "như cũ"?

## Ba quy tắc cho một bể khuấy {#sec:cnv-stirred-tank}

Lấy một cái bể tròn có cánh khuấy ở giữa. Cánh khuấy có đường kính $D_\mathrm s$ và quay $N$ vòng trong một giây. Nó cần bao nhiêu công suất? Hãy đếm: công suất, $\rho$, $\eta$, $N$ và $D_\mathrm s$ là năm đại lượng, còn kg, m và s là ba đơn vị. Vậy có hai con số thuần tuý. Một số là số Reynolds, $\rho N D_\mathrm s^2/\eta$. Số kia là *chuẩn số công suất*
$$ N_\mathrm p = \frac{P}{\rho N^3 D_\mathrm s^5} . $$ {#eq:cnv-power-number}

Trong dòng chảy rối của một cái bể có tấm chắn, là những thanh dẹt gắn dọc thành bể, $N_\mathrm p$ không còn phụ thuộc vào số Reynolds. Với cánh khuấy bản phẳng thông thường, nó vào khoảng 5, đây là số tròn của chúng tôi. Từ đó có quy tắc thứ nhất. Khi hình dạng không đổi, thể tích tăng theo $D_\mathrm s^3$, nên công suất cho mỗi lít tăng theo $N^3D_\mathrm s^2$.

Quy tắc thứ hai nói về đầu cánh. Tốc độ của nó là $\pi N D_\mathrm s$.

Quy tắc thứ ba nói về thời gian. *Thời gian trộn* $t_\mathrm m$ là khoảng thời gian để một giọt phẩm màu lan ra khắp bể đến mức 95 phần trăm. Các phép đo trong những bể có tấm chắn, cao bằng rộng, nằm gần công thức thực nghiệm này [@bagmark2024]:
$$ N\,t_\mathrm m = \frac{\qty{5.2}{}}{N_\mathrm p^{1/3}}\left(\frac{T}{D_\mathrm s}\right)^2 . $$ {#eq:cnv-mixing-time}
Ở đây $T$ là bề ngang của bể chứ không phải nhiệt độ. Vế phải chỉ có những con số thuần tuý. Vậy với một hình dạng, bể trộn đều sau một *số vòng quay* cố định, bể to hay nhỏ cũng thế. Trong một phép thử của luận văn mà chúng tôi lấy công thức, nó cho 3,7 s khi phép đo cho 3,4 s, và cho 7,5 s khi phép đo cho 7,1 s.

Thời gian trộn này không phải thời gian lưu trung bình trong bể ở Tập T1. Thời gian kia nói một phần chất lỏng ở lại bao lâu. Thời gian này nói bao lâu thì không ai còn nhận ra nó đã vào ở chỗ nào.

## Bạn chỉ giữ được một thứ {#sec:cnv-what-stays}

Bây giờ cho mọi chiều dài gấp mười. Bạn chỉ có một cái núm để vặn, là $N$. Bạn sẽ giữ nguyên con số nào?

::: example ex:cnv-ten-times (Chiều dài gấp mười, ba cách chọn)
Bể nhỏ chứa 1,0 L. Nó rộng 10,8 cm, cánh khuấy rộng 3,6 cm và quay 10 vòng trong một giây. Ba quy tắc cho 0,31 W, tốc độ đầu cánh 1,1 m/s và thời gian trộn 2,7 s.

*Cùng công suất cho mỗi lít.* $N^3D_\mathrm s^2$ giữ nguyên, nên $N$ nhân với $10^{-2/3}$ = 0,22. Cánh khuấy quay 2,2 vòng trong một giây. Đầu cánh chạy nhanh gấp 10 × 0,22 = 2,2 lần. Trộn lâu gấp 1/0,22 = 4,6 lần, tức là 13 s.

*Cùng tốc độ đầu cánh.* $N$ còn một phần mười. Công suất cho mỗi lít nhân với $0{,}1^3\times10^2$, còn một phần mười. Trộn lâu gấp 10 lần, 27 s.

*Cùng số Reynolds.* $ND_\mathrm s^2$ giữ nguyên, nên $N$ còn một phần trăm. Công suất cho mỗi lít nhân với $0{,}01^3\times10^2$, còn một phần vạn. Trộn lâu gấp 100 lần, gần 5 phút.

*Nhìn lại.* Đây là lời giải cho câu hỏi ở trang đầu. Cách chọn thứ ba làm nhiều người bất ngờ. Số Reynolds cho biết *kiểu* dòng chảy, mà trong bể lớn thì đằng nào nó cũng lớn. Giữ nguyên nó ở đây chẳng ích gì.
:::

::: figure fig:cnv-seven-lines-of-growth {fig=t2-05-seven-lines-of-growth width=1}
Bảy đại lượng thay đổi thế nào khi mọi chiều dài tăng gấp mười và công suất cho mỗi lít giữ nguyên. Trục chia theo luỹ thừa của mười. Có một đường nằm yên ở 1, vì chúng ta đã chọn như thế.
:::

Nếu bạn muốn giữ nguyên *thời gian* trộn thì sao? Khi ấy $N$ phải giữ nguyên, và công suất cho mỗi lít gấp 100 lần. Bể nhỏ cần 0,31 W. Bể lớn sẽ cần 31 kW, bằng mười lăm cái ấm điện. Chẳng ai trả tiền cho việc ấy, và cánh khuấy sẽ chạy 11 m/s (@fig:cnv-choose-what-stays).

::: figure fig:cnv-choose-what-stays {fig=t2-05-choose-what-stays width=1 interactive=cnv-choose-what-stays}
Bốn cách chọn cho cùng một bước từ 1 L lên 1000 L. Trong mỗi nhóm thanh, chỗ được chọn có giá trị một. Tính bằng ba quy tắc. Trên màn hình, bạn chọn thứ được giữ nguyên và chọn bể lớn lên bao nhiêu lần.
:::

## Bức vách bị tụt lại {#sec:cnv-wall-falls-behind}

Có hai thứ tự lớn lên, chẳng cần cánh khuấy nào. Thể tích tăng theo lập phương của chiều dài, còn diện tích vách tăng theo bình phương. Vì vậy phần vách cho mỗi lít giảm tỉ lệ nghịch với chiều dài (@fig:cnv-cooling-jacket-loses).

::: figure fig:cnv-cooling-jacket-loses {fig=t2-05-cooling-jacket-loses width=1}
Diện tích vách cho mỗi lít theo thể tích, với những cái bể cao bằng rộng. Hai chấm là hai cái bể ở trang đầu. Con số cạnh mỗi chấm là độ chênh nhiệt độ cần có để lấy đi 10 W cho mỗi lít, với $h$ = 500 W/(m² K).
:::

Lấy một hỗn hợp toả 10 W ở mỗi lít. Trong bể 1 L, vách phải cho 217 W/m² đi qua. Với 500 W/(m² K) thì cần 0,4 °C. Trong bể 1000 L là 2170 W/m² và 4,3 °C. Nếu mỗi lít toả 100 W thì sẽ là 43 °C. Vậy một hỗn hợp vẫn mát ở trên bàn có thể nóng lên trong nhà xưởng, dù công thức y nguyên. Vì lí do này, không ai tự mình làm một lượng lớn hơn của một hỗn hợp tự nóng lên, ở nhà cũng như ở trường. Điều này có nghĩa gì với một phản ứng càng nóng càng nhanh là chuyện của Tập T6 và T8. Đó là một trong những lí do khiến không ai đi từ cái bình lên nhà máy trong một bước.

Bây giờ đến món súp. Nồi lớn cần mật độ dòng gấp mười qua mỗi xentimét vuông. Với $h$ = 2000 W/(m² K), đáy nồi nhỏ nóng hơn súp 30 °C. Ở nồi lớn sẽ là 300 °C, nếu trước đó súp chưa sôi và chưa cháy. Người nấu có ba lối thoát. Vặn nhỏ lửa, và súp cần thời gian gấp mười. Hoặc cho nhiệt vào qua nhiều vách hơn, bằng một ống xoắn đặt trong nồi. Hoặc cho chính súp chảy qua một cái ống có màng mỏng. Cách cuối là một thiết bị trao đổi nhiệt, và Chương 7 nói về nó.

## Bước cuối thuộc về các phân tử {#sec:cnv-last-step}

Thời gian trộn cho biết khi nào các khác biệt *lớn* biến mất. Với một phân tử thì như thế đã là trộn đều chưa? Cánh khuấy tạo ra những xoáy lớn bằng bản cánh. Chúng vỡ thành xoáy nhỏ hơn, rồi nhỏ hơn nữa. Chuỗi ấy dừng khi độ nhớt san phẳng các xoáy. Một phép đếm đại lượng cho biết cỡ của những xoáy nhỏ nhất. Nó phụ thuộc vào $\eta/\rho$ tính bằng m²/s và vào công suất cho mỗi kilôgam $\varepsilon$ tính bằng W/kg, tức là m²/s³. Từ hai thứ này chỉ có một cách lập ra một độ dài:
$$ \ell_\mathrm{end} = \left(\frac{(\eta/\rho)^3}{\varepsilon}\right)^{1/4} . $$ {#eq:cnv-smallest-eddy}

::: figure fig:cnv-eddies-to-molecules {fig=t2-05-eddies-to-molecules width=1}
Từ cánh khuấy đến phân tử. Xoáy lớn thì chở, xoáy nhỏ thì gấp, và dưới cỡ của xoáy nhỏ nhất thì chỉ còn đồng xu của Chương 1 làm việc.
:::

Với 0,31 W/kg, độ dài ấy là 0,04 mm. Theo đồng hồ của Chương 1, đường đi qua chỗ này trong khoảng 2 s, và những nếp gấp cuối cùng còn làm nó nhanh hơn. Bây giờ nhìn sang bể lớn. Cùng công suất cho mỗi lít thì $\varepsilon$ như nhau, nên những xoáy nhỏ nhất có *cùng một cỡ*. Bước cuối mất cùng một khoảng thời gian trong cả hai bể. Cái dài ra là quãng đường đi khắp bể.

Đây là câu đáng nhớ nhất về việc một cái bể lớn lên: *khi công suất cho mỗi lít giữ nguyên, chuyện xảy ra ở chỗ nhỏ vẫn như cũ, còn thứ phải đi hết quãng đường thì lâu hơn.*

## Một phép thử nhỏ nói thật {#sec:cnv-test-that-tells}

Một nhà hoá học muốn biết công thức của mình có chạy được ở 1000 L không. Ở đó, trộn sẽ mất 13 s. Trong cái bình trên bàn chỉ mất 3 s, nên cái bình nói "mọi thứ đều ổn". Nhưng cái bình có thể nói dối. Mẹo là cố ý khuấy *cái bình* cho dở, đến khi thời gian trộn của nó cũng là 13 s (@fig:cnv-test-that-tells).

::: figure fig:cnv-test-that-tells {fig=t2-05-test-that-tells width=1}
Ba cái bể. Bể bên trái được khuấy tốt và không cho biết gì về nhà máy. Bể ở giữa được khuấy chậm, để thời gian trộn của nó bằng của bể lớn. Nếu công thức hỏng trong bể ở giữa thì nó cũng sẽ hỏng trong bể bên phải.
:::

Theo @eq:cnv-mixing-time, muốn thế cánh khuấy trong bình phải quay 2,2 vòng trong một giây chứ không phải 10. Nếu sản phẩm ra vẫn như cũ thì với công thức này, việc trộn không quan trọng. Nếu nó kém đi, bạn biết trước khi có ai dựng bể. Một phép thử nhỏ tốt không phải là bản sao nhỏ của cỗ máy lớn. Nó giữ đúng một thứ quan trọng, và để mặc những thứ khác.

Vậy trước hết hãy tìm xem *cái gì* quan trọng. Đó là thời gian trộn, là phần vách cho mỗi lít, là cỡ của những xoáy nhỏ nhất, hay là đầu cánh có thể chém vỡ tinh thể? Bạn tìm ra theo cách của tập sách này. Hãy ghi các khoảng thời gian ra, tìm bước chậm nhất, và giữ lấy bước ấy.

::: check chk:small-tank-large-tank
1. Một cái bể tăng từ 1 L lên 8 L với cùng hình dạng. Chiều dài, diện tích vách và phần vách cho mỗi lít thay đổi bao nhiêu lần?
2. Trong bước ấy, bạn giữ nguyên tốc độ đầu cánh. Thời gian trộn thay đổi thế nào?
3. Một phản ứng trong bể cần ba giờ, còn trộn mất 13 s. Bạn có phải lo về việc trộn không?
4. Vì sao người chỉ giữ nguyên số Reynolds lại nhận được một cái bể lớn trộn dở?
:::
