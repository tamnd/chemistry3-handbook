---
title: Một trung bình vọt lên
source: content/M1-polymer-chemistry/06-networks-and-gels/03-one-average-runs-away.md
source_hash: e5c29ff1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một mẫu ngay trước điểm gel. Nó vẫn chảy. Hai trung bình của nó nói gì? Một trung bình báo động, còn trung bình kia chẳng nhận thấy gì.

## Đứng trên một đơn vị {#sec:gel-stand-on-a-unit}

Trong @sec:flr-stand-on-a-unit bạn đã đánh dấu ngẫu nhiên một đơn vị và hỏi độ dài mạch của nó. Câu trả lời là trung bình khối. Ta làm như thế với một cái cây gồm các đơn vị ba cánh tay.

Trước hết chỉ nhìn một cánh tay. Gọi $b$ là số đơn vị trung bình trong *nhánh* nằm sau một liên kết nối. Nhánh bắt đầu bằng một đơn vị. Đơn vị này có thêm hai cánh tay, và mỗi cánh tay có một liên kết nối với khả năng $p$, sau đó lại là một nhánh cùng kiểu. Vậy
$$ b = 1 + 2p\,b, \qquad b = \frac{1}{1-2p}. $$ {#eq:gel-branch}

::: derivation der:gel-mass-average (Cả hai trung bình của cái cây) {lean="none: hai trung bình của một phép đếm"}
*Trung bình khối.* Đơn vị được đánh dấu tính là một. Nó có ba cánh tay, mỗi cánh tay có một liên kết nối với khả năng $p$ và sau đó là một nhánh $b$ đơn vị:
$$ X_\mathrm{w} = 1 + 3p\,b = \frac{1+p}{1-2p}. $$ {#eq:gel-mass-average}

*Trung bình số.* Đếm các phân tử, như trong @sec:stg-four-numbers. $N_0$ đơn vị có $3N_0$ cánh tay. Trong đó $3N_0\,p$ đã phản ứng, và hai cánh tay tạo một liên kết nối. Vậy có $\tfrac32N_0\,p$ liên kết nối, và mỗi liên kết nối đã lấy đi một phân tử. Còn lại $N_0(1 - \tfrac32p)$, và
$$ X_\mathrm{n} = \frac{1}{1-\tfrac32p}. $$ {#eq:gel-number-average}
:::

Bây giờ hãy so sánh hai mẫu số. Mẫu số thứ nhất bằng không ở $p = \tfrac12$, đúng điểm gel. Mẫu số thứ hai chỉ bằng không ở $p = \tfrac23$. Ở điểm gel, trung bình số là 4 (@fig:gel-averages-near-the-point).

::: figure fig:gel-averages-near-the-point {fig=m1-06-averages-near-the-point width=1}
Hai trung bình của một hỗn hợp các đơn vị ba cánh tay trước điểm gel. Đường cong trên không có đỉnh. Trục đi lên theo hệ số mười. Kết quả tính.
:::

::: example ex:gel-runaway (Bốn bước đến điểm gel)
Các đơn vị ba cánh tay nối với nhau. Hai trung bình thay đổi thế nào ở đoạn cuối của con đường?

| $p$ | $X_\mathrm{n}$ | $X_\mathrm{w}$ | $\text{Đ}$ |
| --- | --- | --- | --- |
| 0,40 | 2,5 | 7,0 | 2,8 |
| 0,45 | 3,1 | 14,5 | 4,7 |
| 0,49 | 3,8 | 74,5 | 20 |
| 0,499 | 4,0 | 750 | 188 |

*Hãy nhìn hai dòng cuối.* Giữa chúng, chưa đến một trong một trăm cánh tay đã phản ứng. Trung bình khối lớn lên mười lần, còn trung bình số gần như không nhúc nhích.
:::

Làm sao cả hai điều cùng đúng được? Phần lớn các phân tử vẫn là đơn vị đơn lẻ và những cặp. Chúng đông, và trung bình số nghe theo chúng. Một vài phân tử đã thành khổng lồ. Chúng ít, nhưng chúng giữ một phần khối lượng đáng kể, và trung bình khối nghe theo những phân tử này.

Ở điểm gel, *khả năng* để một đơn vị được đánh dấu nằm trong phân tử khổng lồ vẫn bằng không. Chỉ có kích thước trung bình là đã mất giới hạn.

## Một khổng lồ và nhiều phân tử nhỏ {#sec:gel-giant}

Ngay sau điểm ấy đám đông trông thế nào? Chúng tôi cho một chương trình nối ngẫu nhiên 3000 đơn vị có ba cánh tay. Ở $p = 0{,}40$ phân tử lớn nhất có 43 đơn vị. Ở $p = 0{,}55$ nó có 1399, gần một nửa của tất cả, còn phân tử thứ hai chỉ có 35 (@fig:gel-giant-among-small).

::: figure fig:gel-giant-among-small {fig=m1-06-giant-among-small width=1}
Mười phân tử lớn nhất trong 3000 đơn vị có ba cánh tay, ở ba độ chuyển hoá. Ở 0,4 và 0,5 chúng là một gia đình. Ở 0,55 một phân tử đã ăn hết các phân tử khác. Mô phỏng.
:::

Không bao giờ có khổng lồ thứ hai. Nếu có hai, mỗi phân tử với vô số cánh tay tự do, thì giữa chúng sẽ có ngay một liên kết nối.

## Phần nào còn rời {#sec:gel-what-is-loose}

Sau điểm gel, vật liệu có hai phần. Tấm lưới là [phần gel]{.idx}. Các phân tử rời nằm trong nó là [phần sol]{.idx}, và một dung môi tốt rửa chúng ra được. Phần rời lớn bao nhiêu?

::: derivation der:gel-loose-share (Phần rời với ba cánh tay) {lean="none: một phương trình bậc hai có hai nghiệm"}
*Một cánh tay.* Gọi $u$ là khả năng để con đường đi qua một cánh tay dừng lại ở đâu đó. Nó dừng ngay nếu không có liên kết nối, với khả năng $1 - p$. Nếu có liên kết nối thì nó dừng khi *cả hai* cánh tay tiếp theo đều dừng, với khả năng $u^2$. Vậy
$$ u = (1-p) + p\,u^2. $$ {#eq:gel-arm-ends}

*Giải phương trình.* Một nghiệm là $u = 1$: mọi con đường đều dừng. Nghiệm này đúng ở dưới điểm gel. Nghiệm kia là
$$ u = \frac{1-p}{p}. $$ {#eq:gel-arm-root}
Nó nhỏ hơn 1 khi $p$ lớn hơn $\tfrac12$, và từ đó trở đi nó là nghiệm đúng.

*Một đơn vị.* Một đơn vị là rời khi cả ba cánh tay của nó đều đi đến chỗ dừng. Việc này có khả năng $u^3$, vậy phần rời của khối lượng là
$$ w_\mathrm{sol} = \left(\frac{1-p}{p}\right)^3. $$ {#eq:gel-loose}
:::

Hãy thử lại nghiệm: đặt nó vào @eq:gel-arm-ends. Vế phải là $(1-p) + (1-p)^2/p = (1-p)/p$, và đó lại là $u$.

::: example ex:gel-share (Phần rời mất đi nhanh đến đâu?)
Ở $p = 0{,}55$ nghiệm là $0{,}45/0{,}55 = 0{,}818$, và $0{,}818^3 = 0{,}55$. Cũng theo cách ấy:

| $p$ | Phần rời, phần trăm khối lượng | Trong tấm lưới, phần trăm |
| --- | --- | --- |
| 0,50 | 100 | 0 |
| 0,55 | 55 | 45 |
| 0,60 | 30 | 70 |
| 0,70 | 7,9 | 92 |
| 0,80 | 1,6 | 98 |

*Đọc bảng.* Ở 0,60 vẫn còn bốn trong mười cánh tay tự do. Nhưng bảy trong mười đơn vị đã thuộc về một phân tử.
:::

::: figure fig:gel-share {fig=m1-06-gel-share width=1 interactive=gel-share}
Phần khối lượng nằm trong tấm lưới theo độ chuyển hoá, với các đơn vị ba cánh tay. Nó bằng không cho đến điểm gel rồi lên rất dốc. Các điểm đến từ một mô phỏng với 200 000 đơn vị.
:::

Có một chi tiết đáng nhìn. Các phân tử rời sau điểm gel cư xử như một hỗn hợp *trước* điểm ấy. Các phân tử lớn có nhiều cánh tay nhất, nên tấm lưới bắt chúng trước. Những phân tử nhỏ thì còn lại.

## Cái gì chảy và cái gì không {#sec:gel-what-flows}

Một chất lỏng chảy được vì mỗi phân tử đi qua được bên cạnh những phân tử quanh nó. Trước điểm gel, mọi phân tử đều hữu hạn, nên phân tử nào cũng làm được. Chất lỏng đặc sánh dần, vì các phân tử lớn cũng phải chuyển động, và chúng càng lớn thì việc ấy càng khó.

Ở điểm gel xuất hiện phân tử đi từ thành này sang thành kia. Muốn cho nó chảy thì phải bẻ gãy liên kết. Một cú đẩy yếu không làm được. Vậy độ nhớt của chất lỏng không lên đến một con số lớn nào đó. Nó lên không giới hạn (@fig:gel-what-flows).

::: figure fig:gel-what-flows {fig=m1-06-what-flows width=1}
Ba chiếc cốc nằm nghiêng, ở dưới, đúng ở và ở trên điểm gel. Dưới mỗi cốc ghi phần của tấm lưới và trung bình khối của các phân tử rời. Hình vẽ phác với các con số tính được.
:::

Từ đó có một phép thử trên bàn thí nghiệm. Người ta đẩy một mẫu qua lại một chút và đo sự đáp lại. Một chất lỏng cản lại *tốc độ* của cú đẩy. Một chất rắn đẩy ngược lại theo *quãng* bị đẩy. Một máy đo được cả hai phần, và gần điểm gel thì phần thứ hai vượt qua phần thứ nhất. Trong @sec:gel-one-measured, thời điểm vượt qua ấy được lấy làm điểm gel.

::: figure fig:gel-check-which-average-runs {fig=m1-06-check-which-average-runs width=1}
Hai đường cong A và B cho các trung bình của những đơn vị có *bốn* cánh tay như nhau.
:::

::: check chk:gel-one-average-runs-away
1. Đường cong nào trong @fig:gel-check-which-average-runs là trung bình khối? Nó vọt lên ở độ chuyển hoá nào, và vì sao ở đó?
2. Với bốn cánh tay như nhau, trung bình số là $1/(1-2p)$. Ở điểm gel nó lớn bao nhiêu?
3. Một mẫu các đơn vị ba cánh tay có $X_\mathrm{n} = 2{,}5$. $p$ là bao nhiêu? Mẫu còn chảy không?
4. Ở $p = 0{,}6$ có người rửa hết phần rời ra. Phần nào của khối lượng mất đi?
:::
