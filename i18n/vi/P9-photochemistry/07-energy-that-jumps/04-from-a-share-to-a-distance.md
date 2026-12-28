---
title: Từ một phần đến một khoảng cách
source: content/P9-photochemistry/07-energy-that-jumps/04-from-a-share-to-a-distance.md
source_hash: 47002674
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ ta biết khoảng cách và hỏi về phần nhảy sang. Trong phòng thí nghiệm thì ngược lại. Người ta đo một phần, và muốn có khoảng cách.

## Đọc đường cong từ bên cạnh {#sec:rul-from-the-side}

::: figure fig:rul-share-to-distance {fig=p9-07-share-to-distance width=1}
Vẫn đường cong ấy, đọc từ bên cạnh. Đi vào ở phần nhảy sang bên trái và đi xuống ở khoảng cách. Ba dấu thuộc về @ex:rul-share-to-distance. Một mô hình với $R_0$ = 5,85 nm.
:::

Hãy giải @eq:rul-share để tìm khoảng cách. Lật ngược cả hai vế, bớt đi một, rồi lấy căn bậc sáu:

$$ r = R_0\left(\frac{1}{\Phi_\mathrm{T}} - 1\right)^{1/6} . $$ {#eq:rul-distance}

Máy tính bỏ túi không có phím căn bậc sáu thì có thể lấy căn bậc hai trước, rồi căn bậc ba. Thứ tự không quan trọng.

::: example ex:rul-share-to-distance (Ba phần, ba khoảng cách)
*Câu hỏi.* Với mTurquoise2 và mVenus, $R_0$ = 5,85 nm. Ba mẫu cho các phần 0,8; 0,5 và 0,2. Hai protein cách nhau bao xa?

*Đoán trước đã.* Mẫu thứ nhất gần hơn 5,85 nm, mẫu thứ hai ở đúng đó, và mẫu thứ ba xa hơn.

*Cách làm.*

- Với 0,8: $1/0{,}8 - 1 = 0{,}25$, căn bậc sáu là 0,794, và $r$ = 4,6 nm.
- Với 0,5: $1/0{,}5 - 1 = 1$, và $r$ = 5,9 nm.
- Với 0,2: $1/0{,}2 - 1 = 4$, căn bậc sáu là 1,26, và $r$ = 7,4 nm.

*Nhìn lại.* Phần nhảy sang giảm từ 0,8 xuống 0,2, theo hệ số bốn. Khoảng cách tăng 1,6 lần. Hãy đặt 7,4 nm trở lại @eq:rul-share để thử: $(7{,}4/5{,}85)^6 = 4{,}1$, và phần ấy là 0,20.
:::

## Nó có thể sai đến đâu? {#sec:rul-doubt}

Không phần nào chính xác tuyệt đối. Giả sử nó là 0,50 với độ không đảm bảo 0,05. Khi đó khoảng cách có độ không đảm bảo bao nhiêu?

::: derivation der:rul-doubt (Từ độ không đảm bảo của một phần đến độ không đảm bảo của một khoảng cách) {lean="none: độ dốc của một hàm số"}
**Bước 1.** Viết @eq:rul-share thành $(r/R_0)^6 = 1/\Phi_\mathrm{T} - 1$.

**Bước 2.** Thay đổi cả hai vế một chút. Ở bên trái, khi $r$ thay đổi một phần nhỏ $\Delta r/r$ của chính nó, luỹ thừa sáu thay đổi gấp sáu lần phần ấy. Ở bên phải, $1/\Phi_\mathrm{T}$ thay đổi $\Delta\Phi_\mathrm{T}/\Phi_\mathrm{T}^2$. Bỏ qua các dấu,
$$ 6\,\frac{\Delta r}{r}\left(\frac{1}{\Phi_\mathrm{T}} - 1\right) = \frac{\Delta\Phi_\mathrm{T}}{\Phi_\mathrm{T}^2} . $$

**Bước 3.** Dấu ngoặc là $(1 - \Phi_\mathrm{T})/\Phi_\mathrm{T}$. Giải ra:
$$ \frac{\Delta r}{r} = \frac{\Delta\Phi_\mathrm{T}}{6\,\Phi_\mathrm{T}\,(1 - \Phi_\mathrm{T})} . $$ {#eq:rul-doubt}

**Kiểm tra.** Tích $\Phi_\mathrm{T}(1 - \Phi_\mathrm{T})$ lớn nhất ở một nửa. Ở đó độ không đảm bảo nhỏ nhất. Về phía 0 và về phía 1, tích ấy tiến về 0, và độ không đảm bảo tăng quá mọi giới hạn.
:::

::: figure fig:rul-blind {fig=p9-07-where-the-ruler-is-blind width=1}
Độ không đảm bảo của khoảng cách khi phần nhảy sang có độ không đảm bảo 0,05, tính bằng @eq:rul-doubt. Giữa 0,2 và 0,8 nó ở gần 3 đến 5 phần trăm. Ở cả hai đầu, cái thước bị mù. Một mô hình.
:::

Hình cho thấy một thung lũng có đáy rộng. Giữa các phần 0,2 và 0,8, cái thước tốt. Ở 0,05 và 0,95, cũng một sai số nhỏ như thế của phần nhảy sang làm thành 18 phần trăm của khoảng cách. Ở 0,02, công thức sẽ nói 42 phần trăm. Đến lúc ấy độ không đảm bảo đã lớn hơn chính phần nhảy sang, và câu trả lời trung thực duy nhất là "xa hơn khoảng 1,6 $R_0$, hoặc hoàn toàn không có bên nhận".

Điểm cuối này đáng để ta dừng lại. *Một phần bằng 0 có nhiều hơn một lí do.* Bên kia có thể ở quá xa. Nó có thể vắng mặt. Nó có thể đứng ngang. Nó có thể ở đó mà bị hỏng, nên không nhận được gì. Cái thước không phân biệt được những điều này.

::: example ex:rul-doubt (Hai độ không đảm bảo cho một khoảng cách)
*Câu hỏi.* Người ta đo được phần 0,50 ± 0,05 với một cặp có $R_0$ = 5,9 nm. Khoảng cách Förster có độ không đảm bảo 7 phần trăm. Hai chất màu cách nhau bao xa, và điều đó chắc đến đâu?

*Từ phần nhảy sang.* $0{,}05/(6 \times 0{,}5 \times 0{,}5) = 0{,}033$, tức 3,3 phần trăm. Đó là 0,2 nm.

*Từ tầm với.* Trong @eq:rul-distance, $R_0$ là một thừa số ở phía trước. Vậy 7 phần trăm của $R_0$ là 7 phần trăm của $r$, tức 0,4 nm.

*Gộp lại.* Hai sai số không biết gì về nhau. Vậy ta cộng bình phương của chúng: $\sqrt{3{,}3^2 + 7^2} = 7{,}7$ phần trăm, tức 0,5 nm. Khoảng cách là 5,9 ± 0,5 nm.

*Nhìn lại.* Phần lớn hơn của độ không đảm bảo không đến từ phép đo phần nhảy sang. Nó đến từ cái vạch trên thước. Nếu bạn đo phần ấy tốt hơn mười lần, bạn được 7,0 phần trăm thay cho 7,7.
:::

Nhưng với nhiều câu hỏi thì có một lối thoát. Giả sử bạn chỉ muốn biết một protein có *dài ra* khi gắn với một thứ gì đó không. Bạn đo hai phần với cùng một cặp chất màu. Nếu $R_0$ sai thì nó sai theo cùng một hệ số trong cả hai, và hệ số ấy biến mất khỏi tỉ số:

$$ \frac{r_2}{r_1} = \left(\frac{1/\Phi_{\mathrm{T},2} - 1}{1/\Phi_{\mathrm{T},1} - 1}\right)^{1/6} . $$

Bạn đã gặp điều này ở Chương 5. Khi một chất chuẩn dịch đi, mọi kết quả dịch theo, còn các tỉ số giữa chúng ở lại (@sec:qyd-from-to). Vậy một cái thước loại này hợp với những thay đổi hơn là với những độ dài. Điều đó chỉ đúng nếu sự thay đổi không chạm đến chính $R_0$. Nếu việc gắn làm một chất màu dính lại, $\kappa^2$ không còn như cũ.

::: figure fig:rul-check-doubt {fig=p9-07-check-give-the-doubt width=1}
Cho @chk:rul-doubt. Ba phần đo được kèm độ không đảm bảo, vẽ trên đường cong của một cặp có $R_0$ = 6,0 nm. Các con số tự nghĩ ra.
:::

::: check chk:rul-doubt
1. Trong @fig:rul-check-doubt, cả ba phần có cùng độ không đảm bảo 0,04. Khoảng cách nào có độ không đảm bảo nhỏ nhất?
2. Hãy cho biết khoảng cách của điểm B, kèm độ không đảm bảo đến từ phần nhảy sang.
3. Có người viết cho điểm C: "khoảng cách là 3,7 nm". Bạn sẽ viết gì?
:::
