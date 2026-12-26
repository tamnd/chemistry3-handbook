---
title: Con đường đến với chim cánh cụt
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/06-the-road-to-the-penguins.md
source_hash: d240e371
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một thế giới có ba chiếc hộp {#sec:mvl-small-world}

Bây giờ ta có đủ mọi thứ cho căn phòng kín ở trang đầu. Ta làm nó rộng bằng một kilômét vuông.

*Thế giới nhỏ.* Một kilômét vuông của Trái Đất, bên trên có một kilômét không khí. Bảy phần mười mặt đất là nước sâu mười mét, ba phần mười là đất, và ta tính 15 xentimét đất trên cùng. Như vậy có $10^{9}$ m³ không khí, $7\times 10^{6}$ m³ nước và $6{,}75\times 10^{7}$ kg đất với 2 phần trăm carbon hữu cơ. Ta cho một chất vào, đậy nắp lại rồi đợi đến khi không còn gì thay đổi nữa. Không có gì bị phá vỡ, và không có gió. Thế giới này là tự nghĩ ra, và các kích thước của nó không xa mấy so với Trái Đất.

::: derivation der:mvl-three-boxes (Nó ở đâu?)
Gọi nồng độ trong nước là $c$. Khi đó hai nồng độ kia suy ra từ các tỉ số:

- trong không khí, mỗi mét khối có $K_\mathrm{aw}c$, nên tất cả có $K_\mathrm{aw}V_\mathrm{a}\,c$;
- trong nước có $V_\mathrm{w}\,c$;
- trong đất có $K_\mathrm{d}M_\mathrm{s}\,c$, với $M_\mathrm{s}$ là khối lượng của đất.

Hãy cộng cả ba. Ẩn số $c$ có mặt trong mọi số hạng, nên nó biến mất khỏi *phần*:
$$ \text{phần của không khí} = \frac{K_\mathrm{aw}V_\mathrm{a}}{K_\mathrm{aw}V_\mathrm{a} + V_\mathrm{w} + K_\mathrm{d}M_\mathrm{s}}, $$ {#eq:mvl-shares}
và với hai hộp kia cũng như vậy. Bạn không cần biết đã cho vào bao nhiêu. Bạn đã đổi mỗi hộp lấy lượng nước chứa được bằng ấy, như trong @sec:mvl-size-counts.
:::

::: lean der:mvl-three-boxes
**Máy tính đã kiểm tra điều này.** Lean kiểm tra phần của không khí đúng như công thức ở đây. Nó cũng kiểm tra điều đó cho số hộp bất kì: tổng lượng biến mất khỏi mỗi phần, và các phần cộng lại bằng 1. Việc mỗi hộp chứa một lượng tỉ lệ với $c$ thì đưa vào làm giả thiết. Điều này cần một căn phòng kín và đủ thời gian.
:::

::: example ex:mvl-small-world (DDT và benzene trong thế giới nhỏ)
Hãy lấy DDT với $K_\mathrm{aw} = 3{,}4\times 10^{-4}$ và $K_\mathrm{d} = 3030$ L/kg, và benzene với $K_\mathrm{aw} = 0{,}22$ và $K_\mathrm{d} = 1{,}4$ L/kg. Chúng ở đâu?

Trước hết hãy đoán: xem lại điều bạn đã viết ở trang đầu.

Phép tính, theo đơn vị triệu mét khối nước. Hãy cẩn thận với đất: 1 L/kg là 0,001 m³/kg.

| | DDT | benzene |
| --- | ---: | ---: |
| không khí, $K_\mathrm{aw}V_\mathrm{a}$ | 0,34 | 224 |
| nước, $V_\mathrm{w}$ | 7,0 | 7,0 |
| đất, $K_\mathrm{d}M_\mathrm{s}$ | 204 | 0,096 |
| tổng | 212 | 231 |
| phần của không khí | 0,16 % | 96,9 % |
| phần của nước | 3,3 % | 3,0 % |
| phần của đất | 96,5 % | 0,04 % |

*Điều này có nghĩa là:* bạn tìm benzene trong không khí và tìm DDT trong đất, còn trong ao thì có một ít của cả hai. Nếu ở trang đầu bạn đã chọn hai câu này thì bạn đúng. Nhưng hãy đọc lại phần đầu tiên của DDT. Phần ấy không bằng 0.
:::

::: figure fig:mvl-small-world {fig=e2-02-small-world width=1}
Thế giới nhỏ sau một thời gian dài, với các phần của DDT và của benzene trong ba chiếc hộp. Tính trong @ex:mvl-small-world. Các hộp không vẽ đúng tỉ lệ.
:::

*Ta đã lấy hằng số nào?* Về khả năng bay hơi của DDT từ nước, bản hồ sơ ghi $8{,}3\times 10^{-6}$ atm m³/mol, và từ đó $K_\mathrm{aw} = 3{,}4\times 10^{-4}$. Giá trị mà ta lấy từ bộ sưu tập của Sander cho @fig:mvl-kaw-ladder thì cho $4{,}5\times 10^{-4}$. Hai giá trị lệch nhau một phần ba. Với giá trị thứ hai, phần của không khí là 0,21 phần trăm thay vì 0,16. Người nào từng đo một phân tử như vậy cũng không ngạc nhiên, và trong mục này không có gì phụ thuộc vào chỗ lệch ấy.

Đây là thế giới đơn giản nhất mà ta có thể dựng. Những thế giới như vậy, thêm vài chiếc hộp nữa, được dùng để đánh giá một chất mới trước khi có ai làm ra một tấn chất ấy. Chúng cần đúng bốn con số này.

::: figure fig:mvl-where-does-it-end {fig=e2-02-where-does-it-end width=1 interactive=where-does-it-end}
Chiếc hộp chứa nhiều nhất trong thế giới nhỏ, ứng với mỗi cặp tỉ số, và năm phân tử của ta trên bản đồ. Hãy kéo điểm đi và đọc ba phần. Tính bằng @eq:mvl-shares.
:::

## Phần nhỏ, con đường lớn {#sec:mvl-small-share}

Mười sáu phần trăm của một phần trăm. Đến đây phần đông mọi người dừng lại và nói: vậy là nó không bay hơi, nó ở lại trên ruộng.

Bây giờ hãy mở nắp ra. Một cơn gió mười mét mỗi giây đi qua kilômét vuông ấy trong một trăm giây. Nó mang không khí đi, và cùng với không khí là 0,16 phần trăm kia. Trong đất xảy ra chuyện gì? Cân bằng của đất bị phá vỡ. Một số phân tử rời đất và lấp vào không khí mới. Gió lại mang chúng đi. Rồi đến một trăm giây tiếp theo.

Nếu lần nào đất cũng lấp đầy không khí được ngay thì một nửa lượng DDT sẽ mất trong mười hai giờ. Thật ra không nhanh như thế, còn xa mới bằng. Phân tử trước hết phải thoát ra từ bên trong hạt đất rồi tìm đường lên giữa các hạt, và việc này mất nhiều tuần, nhiều tháng, nhiều năm. Các chu kì bán huỷ trong @sec:mvl-range đã nói với ta điều đó. Nhưng hãy xem phép tính đã cho thấy gì. *Phần trong không khí nói rằng cửa đang mở. Phân tử đi qua cửa nhanh đến đâu lại là một con số khác.* Một phần nhỏ không phải là bức tường. Đó là một cánh cửa nhỏ mở suốt ngày đêm.

::: figure fig:mvl-small-share {fig=e2-02-small-share-large-road width=1}
Một phân tử vốn nằm trong đất đến được vùng băng như thế nào. Nó bay lên vào không khí ấm, đi xa, rơi xuống ở nơi lạnh, đợi, rồi lại bay lên. Mỗi chặng dừng có thể kéo dài nhiều năm, còn mỗi chuyến bay thì vài ngày. Hình vẽ.
:::

*Nó đi được bao xa?* Từ 30° nam, nơi có những cánh đồng, đến bờ biển Nam Cực ở 65° nam là khoảng 3900 kilômét. Một cơn gió đều 10 m/s cần bốn ngày rưỡi. Không cơn gió nào thổi thẳng lâu như thế, nên hãy coi đó là thời gian ngắn nhất. Phân tử có tồn tại lâu đến vậy không? Với DDT ở thể hơi, bản hồ sơ ước tính chu kì bán huỷ 37 giờ, vì trong không khí có OH. Sau 108 giờ còn lại 13 phần trăm. Bản hồ sơ nói thêm rằng khoảng một nửa lượng DDT trong không khí bám trên các hạt bụi, và ở đó nó có thể đi xa [@atsdrddt2022].

Ước tính này tốt đến đâu? Scheringer và cộng sự đưa những thời gian sống ngắn như vậy vào các mô hình của cả Trái Đất, rồi so với những gì tìm thấy ở nơi cách xa mọi nguồn. Với một số thuốc trừ sâu có chlorine, hai bên khó mà khớp nhau [@scheringer2004]. Các phân tử đã đến nơi, vậy có lẽ chúng tồn tại lâu hơn ước tính. Đây là một ví dụ hay cho cuốn sổ ba cột. Việc đến nơi thì đo được. Thời gian sống thì tính ra.

*Và vì sao nó ở lại đó?* Bạn đã biết cái bơm rồi. Ở 0 °C, tỉ số không khí-nước nhỏ hơn chín lần so với ở 25 °C. Một phân tử rơi xuống nước lạnh, xuống tuyết hay xuống băng ít bay lên lại hơn nhiều. Ở vùng ấm nó nhảy từng bước, ở vùng lạnh nó ngồi yên. Bản hồ sơ gọi đó là sự chưng cất toàn cầu [@atsdrddt2022].

Đừng nói quá chuyện này. Gió không mang phần lớn DDT đến hai cực. Wania và Su nghiên cứu điều đó cho một họ phân tử khác có chlorine, các PCB. Mô hình của họ cho ra những quy luật đúng như đo được ở phương bắc, và trong mô hình ấy chỉ một phần nhỏ PCB của thế giới đã chuyển lên đó [@waniasu2004]. Một phần nhỏ của một lượng lớn là đủ.

## Cuối con đường {#sec:mvl-penguin}

Bây giờ hãy kể lại cả con đường, mỗi bước kèm con số của nó.

1. Một phân tử DDT nằm trong đất của một cánh đồng ấm. Phần lớn thời gian nó bị giữ lại, vì $K_\mathrm{d}$ là 3000 L/kg.
2. Trong một khoảnh khắc nó ở trong không khí giữa các hạt đất, vì $K_\mathrm{aw}$ nhỏ chứ không bằng 0. Gió mang nó đi.
3. Nó bay nhiều ngày. Ở thể hơi, 13 phần trăm đến được nơi, còn phần bám trên bụi thì đến được nhiều hơn.
4. Nó rơi xuống cùng với tuyết. Trời lạnh, và nó hầu như không bay lên nữa.
5. Trong biển, nó đi từ nước vào mọi thứ có mỡ, vì $K_\mathrm{ow}$ là tám triệu. Động vật nhỏ bị động vật lớn hơn ăn, và chim cánh cụt ăn những con ấy.
6. Trong mỡ chim, phân tử ở lại, vì nó không tan trong nước, mà thứ gì không tan trong nước thì cơ thể khó thải ra. Và nó bền.

Bỏ đi một trong những con số này thì chim cánh cụt sạch. Với $K_\mathrm{aw} = 10^{-9}$, nó không bao giờ bay lên. Với $K_\mathrm{ow} = 1$, nó ở lại trong biển, loãng đến mức không ai tìm ra. Với chu kì bán huỷ một ngày, nó không đến nơi. Phải đủ tất cả cùng một lúc.

Đến đây câu chuyện rẽ sang hướng khác. Heidi Geisz và cộng sự đo DDT và sản phẩm của nó là DDE trong chim cánh cụt Adélie ở bờ tây bán đảo Nam Cực [@geisz2008]. DDT vừa từ ruộng ra có nhiều DDT và ít DDE, còn DDT cũ thì ngược lại. Từ năm 1964, tỉ số ấy đã giảm, vậy DDT trong chim cánh cụt những năm 2004 đến 2006 là DDT cũ. Nhưng tổng của hai chất thì *không* giảm trong hơn ba mươi năm. DDT cũ, mà không ít đi. Từ đâu ra?

Họ nghĩ đến băng. Tuyết rơi trong những năm phun thuốc đã thành sông băng. Bây giờ sông băng tan, và nước tan chảy ra biển, mang theo những gì tuyết đã đem đến. Geisz và cộng sự ước tính dọc bờ biển này có 1 đến 4 kilôgam mỗi năm. Còn cả thế giới thì trong một năm, năm 2011, dùng 6553 tấn, theo bản hồ sơ [@atsdrddt2022].

Vài kilôgam. Chưa đến một phần triệu của lượng cả thế giới dùng trong một năm ấy. Nhưng nó đổ vào một dải biển hẹp, nơi chim cánh cụt kiếm ăn. Băng là một chiếc hộp có thời gian lưu dài, và chúng ta đã quên mất nó. Ở dãy Alps, người ta cũng thấy một chuyện tương tự. Trong hai hồ của nước Ý nằm dưới các sông băng, DDT trong trai năm 2005 cao hơn 150 lần so với năm 2003, rất lâu sau lệnh cấm năm 1978, và các tác giả cho rằng nước băng tan là nguyên nhân chính [@bettinetti2008].

DDT không bị cấm ở mọi nơi. Ở một số nước, người ta vẫn được phép phun nó lên mặt trong của tường nhà để chống loài muỗi truyền bệnh sốt rét [@atsdrddt2022]. Ở đó, hai điều tốt đứng đối diện nhau, và không công thức nào cân được chúng. Điều công thức nói được là sau này phân tử sẽ ở đâu.
