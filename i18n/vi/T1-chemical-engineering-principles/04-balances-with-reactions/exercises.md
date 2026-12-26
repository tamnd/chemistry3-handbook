---
title: Bài tập
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/exercises.md
source_hash: a3eb4dbd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy viết phương trình đã cân bằng trước, và đếm xem còn bao nhiêu số tự do trước khi tính. *Không khí* gồm 21 phần trăm oxygen và 79 phần trăm nitơ, tính theo lượng chất. Các con số là số tròn của chúng tôi, trừ khi bên cạnh có ghi nguồn.

## Những bước đầu tiên

::: exercise exr:rxb-candle {level=1 kind=computation}
Một cây nến mất 7,0 g sáp trong một giờ. Ta coi sáp là $\ce{C25H52}$, và toàn bộ sáp cháy thành carbon dioxide và nước.

- *(a)* Cân bằng phương trình.
- *(b)* Mỗi giờ ngọn lửa lấy bao nhiêu gam oxygen?
- *(c)* Nó tạo ra bao nhiêu gam carbon dioxide và bao nhiêu gam nước? Kiểm tra bằng khối lượng.
- *(d)* Trong phòng ấm, một mol khí chiếm khoảng 24 L. Bao nhiêu lít không khí cho lượng oxygen ấy?
:::

::: exercise exr:rxb-atoms-or-molecules {level=1 kind=context}
Propane cháy hoàn toàn, với nhiều không khí hơn mức cần. Với mỗi điều sau, hãy nói xem trước và sau ngọn lửa nó có như nhau không. Mỗi câu nêu một lí do.

- *(a)* Số của tất cả các phân tử.
- *(b)* Số nguyên tử hydrogen.
- *(c)* Số phân tử hydrogen $\ce{H2}$.
- *(d)* Lượng nitơ, $\ce{N2}$.
- *(e)* Khối lượng của tất cả cộng lại.
- *(f)* Khối lượng các phân tử oxygen $\ce{O2}$.
:::

::: exercise exr:rxb-three-words {level=1 kind=data}
Ba nhà máy làm P từ A, mỗi phân tử A cho một phân tử P. Mỗi nhà máy nhận 100 mol A.

| Nhà máy | A còn lại, mol | A đã thành P, mol | A đã thành thứ khác, mol |
| - | --: | --: | --: |
| 1 | 20 | 60 | 20 |
| 2 | 50 | 45 | 5 |
| 3 | 75 | 25 | 0 |

- *(a)* Tìm độ chuyển hoá, độ chọn lọc và hiệu suất của mỗi nhà máy.
- *(b)* Nhà máy nào có hiệu suất tốt nhất? Nhà máy nào làm hỏng ít A nhất cho mỗi mol P?
- *(c)* A rất đắt, và phần còn lại dùng lại được. Bạn muốn có nhà máy nào?
- *(d)* Ở nhà máy nào độ chuyển hoá bằng hiệu suất, và vì sao?
:::

::: exercise exr:rxb-air-for-propane {level=1 kind=computation}
Một bếp cắm trại đặt ngoài trời đốt propane, $\ce{C3H8}$.

- *(a)* Một mol propane cần bao nhiêu mol oxygen và bao nhiêu mol không khí?
- *(b)* 1,00 kg propane cần bao nhiêu kilôgam không khí? Một mol không khí nặng 28,85 g.
- *(c)* Ngọn lửa lấy nhiều hơn 15 phần trăm so với không khí cần thiết. Đó là bao nhiêu kilôgam?
- *(d)* Với 1,00 kg propane, bao nhiêu carbon dioxide và bao nhiêu nước đi ra?
- *(e)* Vì sao loại bếp này chỉ được dùng ngoài trời?
:::

::: exercise exr:rxb-lines-to-table {level=1 kind=data views=true}
Hãy dùng các đường của @fig:rxb-extent-lines, với 100 mol/s nitơ và 240 mol/s hydrogen.

- *(a)* Đọc cả ba lưu lượng tại độ tiến triển 50 mol/s, và lập một bảng có cột "vào" và cột "ra".
- *(b)* Thêm các hàng cho nguyên tử N, nguyên tử H và tất cả phân tử. Hàng nào khớp?
- *(c)* Ở độ tiến triển nào thì ammonia đi ra nhiều bằng hydrogen? Hãy đọc trên hình trước, rồi tính.
- *(d)* Có người cho 330 mol/s hydrogen vào, với lượng nitơ như cũ. Hãy vẽ các đường mới. Bây giờ đường nào chạm đáy trước?
:::

## Hai ý cùng một lúc

::: exercise exr:rxb-school-chimney {level=2 kind=data}
Nồi hơi của một trường học đốt khí thiên nhiên. Máy đo trong ống khói ghi lại phần oxygen của khí khô (@fig:rxb-problem-chimney-of-a-school). Các số chỉ do chúng tôi bịa ra.

::: figure fig:rxb-problem-chimney-of-a-school {fig=t1-04-problem-chimney-of-a-school width=1}
Cho @exr:rxb-school-chimney. Mỗi ngày học một số chỉ, đọc vào giữa ngày.
:::

- *(a)* Dùng @eq:rxb-excess-from-oxygen để tìm phần không khí dư của mỗi ngày.
- *(b)* Với cùng một lượng khí đốt, thứ sáu có nhiều hơn thứ hai bao nhiêu không khí đi qua?
- *(c)* Hãy đưa ra hai cách giải thích khác nhau cho điều đã bắt đầu vào thứ năm.
- *(d)* Chỉ một phép đo nào sẽ phân biệt được hai cách ấy?
- *(e)* Người trông coi toà nhà muốn mở nồi hơi ra xem. Bạn nói gì?
:::

::: exercise exr:rxb-sugar {level=2 kind=computation}
Men biến glucose thành ethanol và carbon dioxide: $\ce{C6H12O6 -> 2C2H5OH + 2CO2}$.

- *(a)* 100 g glucose cho được nhiều nhất bao nhiêu gam ethanol và bao nhiêu gam carbon dioxide?
- *(b)* Trong một bồn, 100 g glucose còn lại 10 g, và có 43 g ethanol. Tìm độ chuyển hoá, độ chọn lọc và hiệu suất.
- *(c)* Phần glucose không còn lại mà cũng không thành ethanol có thể đã trở thành gì?
- *(d)* 100 g glucose cho bao nhiêu lít khí, nếu mỗi mol chiếm 24 L? Vì sao bồn dùng cho việc này không bao giờ được đậy kín?
:::

::: exercise exr:rxb-two-products {level=2 kind=data}
Một nhà máy làm ethene từ ethane, và một phần phản ứng tiếp thành methane:
$$ \ce{C2H6 -> C2H4 + H2} , \qquad \ce{C2H6 + H2 -> 2CH4} . $$
@fig:rxb-problem-sheet-with-two-products cho thấy cái hộp.

::: figure fig:rxb-problem-sheet-with-two-products {fig=t1-04-problem-sheet-with-two-products width=1}
Cho @exr:rxb-two-products. Các lưu lượng tính bằng mol/s, và ở hydrogen có dấu hỏi.
:::

- *(a)* Tìm cả hai độ tiến triển.
- *(b)* Có bao nhiêu hydrogen đi ra?
- *(c)* Kiểm tra nguyên tử carbon và nguyên tử hydrogen.
- *(d)* Tìm độ chuyển hoá, độ chọn lọc và hiệu suất đối với ethene.
- *(e)* Đếm: người ta phải đo bao nhiêu lưu lượng ở phía sau hộp? Trên sơ đồ có ba. Số thứ ba dùng để làm gì?
:::

::: exercise exr:rxb-unknown-fuel {level=2 kind=computation}
Không ai biết thứ gì đang cháy trong một cái lò. Nhiên liệu chỉ có carbon và hydrogen. Khí khô ở ống khói có 11,3 phần trăm carbon dioxide, 3,8 phần trăm oxygen và 84,9 phần trăm nitơ (@fig:rxb-problem-atoms-of-an-unknown-fuel).

::: figure fig:rxb-problem-atoms-of-an-unknown-fuel {fig=t1-04-problem-atoms-of-an-unknown-fuel width=1}
Cho @exr:rxb-unknown-fuel. Ba con số đã biết, và ở hai mũi tên có dấu hỏi.
:::

- *(a)* Lấy 100 mol khí khô. Bao nhiêu oxygen đã đi vào cùng với không khí?
- *(b)* Bao nhiêu trong đó nằm trong carbon dioxide, và bao nhiêu còn thừa? Phần kia ở đâu?
- *(c)* Có bao nhiêu mol nước rời khỏi ngọn lửa? Trong đó có bao nhiêu nguyên tử H?
- *(d)* Trong nhiên liệu, mỗi nguyên tử C có bao nhiêu nguyên tử H đi kèm? So sánh với methane, ethane, propane và butane.
- *(e)* Phần không khí dư là bao nhiêu?
:::

::: exercise exr:rxb-hundred-molecules {level=2 kind=context views=true}
Một trăm phân tử A đi vào một cái hộp. Độ chuyển hoá là 70 phần trăm và độ chọn lọc đối với P là 80 phần trăm.

- *(a)* Vẽ một trăm chấm thành mười hàng, như trong @fig:rxb-hundred-propanes. Dùng ba màu cho ba phần: còn lại, đã thành P, và bị mất.
- *(b)* Vẽ cũng nhà máy ấy thành một hình vuông, như trong @fig:rxb-x-s-y-square.
- *(c)* Hiệu suất là bao nhiêu? Trong mỗi hình, bạn thấy nó ở đâu?
- *(d)* Bây giờ mỗi A cho hai P. Có bao nhiêu phân tử P? Hiệu suất có thay đổi không?
- *(e)* Với một nhà máy có độ chuyển hoá 33,3 phần trăm, bạn sẽ chọn hình nào trong hai hình, và vì sao?
:::

::: exercise exr:rxb-list-of-six {level=2 kind=computation}
Có người viết ra tất cả những phản ứng có thể chạy trong một ngọn lửa ít không khí:

1. $\ce{CH4 + 2O2 -> CO2 + 2H2O}$
2. $\ce{2CH4 + 3O2 -> 2CO + 4H2O}$
3. $\ce{2CO + O2 -> 2CO2}$
4. $\ce{2H2 + O2 -> 2H2O}$
5. $\ce{CO + H2O -> CO2 + H2}$
6. $\ce{CH4 + H2O -> CO + 3H2}$

- *(a)* Có bao nhiêu chất? Hãy viết bảng nguyên tử của chúng.
- *(b)* Có thể có bao nhiêu phản ứng độc lập?
- *(c)* Hãy chỉ ra rằng phản ứng 1 suy ra được từ phản ứng 2 và 3.
- *(d)* Hãy lấy phản ứng 5 và 6 từ các phản ứng 2, 3 và 4.
- *(e)* Bạn biết methane và không khí đi vào. Bạn phải đo bao nhiêu con số ở phía sau ngọn lửa?
:::

::: exercise exr:rxb-compost {level=2 kind=estimation}
Một đống rác vườn nặng 100 kg. Phần khô khoảng 40 kg, và khoảng 45 phần trăm của phần khô là carbon.

- *(a)* Trong nửa năm, một nửa lượng carbon rời đi dưới dạng carbon dioxide. Đó là bao nhiêu kilôgam khí này?
- *(b)* Để làm việc đó, đống rác lấy bao nhiêu oxygen từ không khí?
- *(c)* Đó là bao nhiêu mét khối không khí, nếu mỗi mol chiếm 24 L?
- *(d)* Từ đó suy ra điều gì cho một đống rác ướt và bị nén chặt?
- *(e)* Cuối cùng đống rác nhẹ đi nhiều hơn hẳn phần mà câu (a) giải thích được. Bạn đã quên mũi tên nào nữa?
:::

## Ba sao

::: exercise exr:rxb-derive-excess {level=3 kind=derivation}
Methane cháy hoàn toàn với phần không khí dư $e$.

- *(a)* Viết lượng oxygen, nitơ và carbon dioxide trong ống khói cho 1 mol methane.
- *(b)* Viết phần oxygen $y$ trong khí khô.
- *(c)* Giải ra $e$, và chỉ ra rằng bạn được @eq:rxb-excess-from-oxygen.
- *(d)* Làm như thế với carbon tinh khiết, $\ce{C + O2 -> CO2}$. Bạn được quy tắc nào?
- *(e)* Nhiều người dùng quy tắc ở câu (d) cho khí thiên nhiên, vì nó dễ nhớ. Ở 4 phần trăm oxygen, nó sai bao nhiêu?
:::

::: exercise exr:rxb-yield-is-a-product {level=3 kind=derivation}
Chất phản ứng A thành sản phẩm P trong một phản ứng, và thành những thứ khác trong các phản ứng khác.

- *(a)* Một mol A cho một mol P. Hãy viết $X$, $S$ và $Y$ theo $\dot n_\mathrm{A,in}$, $\dot n_\mathrm{A,out}$ và $\dot n_\mathrm{P,out}$, rồi chỉ ra rằng $Y = XS$. Không có P đi vào.
- *(b)* Bây giờ $\nu_\mathrm{A}$ mol A cho $\nu_\mathrm{P}$ mol P. Hãy sửa các định nghĩa, sao cho cả ba con số vẫn nằm giữa 0 và 1.
- *(c)* Hãy chỉ ra rằng $Y$ không bao giờ lớn hơn $X$ và không bao giờ lớn hơn $S$.
- *(d)* Một nhà máy làm ammonia nhận 100 mol $\ce{N2}$ và 240 mol $\ce{H2}$, và 40 mol $\ce{NH3}$ đi ra. Tìm $X$ của nitơ và của hydrogen. Vì sao chúng khác nhau?
- *(e)* Với dòng vào nào thì hai con số ấy bằng nhau?
:::

::: exercise exr:rxb-atoms-follow {level=3 kind=derivation}
Hãy chỉ ra rằng các phép cân bằng nguyên tử suy ra được từ các phép cân bằng của các chất.

- *(a)* Viết @eq:rxb-extent cho một chất, rồi nhân nó với $a_\mathrm{EJ}$, số nguyên tử E trong J.
- *(b)* Cộng cho tất cả các chất. Tổng nào đứng cạnh độ tiến triển?
- *(c)* Từ "đã cân bằng" nói gì về tổng ấy? Dòng ấy còn lại gì?
- *(d)* Làm lại khi có nhiều phản ứng.
- *(e)* Có đi theo chiều ngược lại được không? Lấy một cái hộp có $\ce{N2}$, $\ce{H2}$ và $\ce{NH3}$. Bạn có bao nhiêu phép cân bằng nguyên tử, và bao nhiêu phép cân bằng của các chất?
:::

::: exercise exr:rxb-can-it-be-solved {level=3 kind=data}
*Có giải được không?* Trong mỗi trường hợp, hãy nói xem còn bao nhiêu số tự do. Đừng giải gì trước khi đếm xong.

- *(a)* Nitơ và hydrogen đi vào cái hộp làm ammonia, và cả hai lưu lượng đã biết. Độ chuyển hoá của nitơ là 20 phần trăm.
- *(b)* Vẫn dòng vào ấy. Về khí đi ra, ta không biết gì, ngoài việc nó gồm nitơ, hydrogen và ammonia.
- *(c)* Một lưu lượng methane đã biết cháy hoàn toàn với một lưu lượng không khí chưa biết. Khí khô trong ống khói có 4 phần trăm oxygen.
- *(d)* Cái hộp của @ex:rxb-two-reactions với cùng dòng vào. Độ chuyển hoá của methane là 78 phần trăm.
- *(e)* Cái hộp làm ammonia với 100 mol/s nitơ và 240 mol/s hydrogen. Ba đồng hồ đo phía sau chỉ 80 mol/s nitơ, 180 mol/s hydrogen và 50 mol/s ammonia.
:::

::: exercise exr:rxb-stove-without-carbon-dioxide {level=3 kind=context}
*Có thể đúng không?* Đây là một mẩu quảng cáo do chúng tôi viết ra cho cuốn sách này. "Bếp mới của chúng tôi đốt khí thiên nhiên mà không có chút carbon dioxide nào. Chỉ có không khí ấm và một ít nước đi ra. Bạn không cần ống khói."

- *(a)* Bếp đốt 1 kg methane. Bao nhiêu carbon đi vào?
- *(b)* Trong ngọn lửa, carbon có thể đi vào những chất nào? Hãy kể ba chất.
- *(c)* Nếu không phải carbon dioxide thì trong mỗi trường hợp bạn sẽ *thấy* gì, hoặc phải sợ điều gì?
- *(d)* Với nhiên liệu nào khác thì câu thứ nhất có thể đúng?
- *(e)* Hãy viết câu trả lời gửi hãng làm bếp, gồm ba câu. Bạn nói gì về câu cuối của quảng cáo?
:::

::: exercise exr:rxb-yield-above-conversion {level=3 kind=data}
Một nhà máy làm P từ A. Bản báo cáo ba ngày ghi:

| Ngày | A vào, mol | A ra, mol | P ra, mol |
| --------- | --: | --: | --: |
| Thứ hai | 200 | 60 | 126 |
| Thứ ba | 200 | 60 | 150 |
| Thứ tư | 200 | 80 | 110 |

- *(a)* Tìm $X$, $S$ và $Y$ của mỗi ngày, nếu mỗi A cho một P.
- *(b)* Ngày nào có chỗ không ổn? Làm sao thấy được điều đó mà không cần tính thêm phép nào?
- *(c)* Phía sau hộp có một bồn chứa P. Nó có thể giải thích ngày này như thế nào?
- *(d)* Một đồng nghiệp nói: "Mỗi A cho *hai* P." Hãy tính lại cả ba ngày. Bây giờ bạn nói gì?
- *(e)* Hãy đưa ra thêm hai lí do khiến trong một bản báo cáo hiệu suất có thể lớn hơn độ chuyển hoá.
:::
