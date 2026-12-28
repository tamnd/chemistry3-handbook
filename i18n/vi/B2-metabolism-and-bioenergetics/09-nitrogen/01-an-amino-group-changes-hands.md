---
title: Một nhóm amino đổi chủ
source: content/B2-metabolism-and-bioenergetics/09-nitrogen/01-an-amino-group-changes-hands.md
source_hash: 5fd77bd1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Phần không cháy {#sec:ure-does-not-burn}

Hãy lấy alanine, một amino acid nhỏ. Hãy lập cho nó hai cuốn sổ, một cho carbon và một cho nitơ.

::: figure fig:ure-two-books-for-one-molecule {fig=b2-09-two-books-for-one-molecule width=1}
Alanine tách làm hai phần. Ba nguyên tử carbon đi đến pyruvate rồi đến CO₂. Nitơ đi sang một phân tử khác và cuối cùng vào urea. Không một N nào kết thúc ở dạng khí.
:::

Phần carbon thì dễ. Thay $\ce{-NH3+}$ bằng =O thì alanine thành pyruvate, mà pyruvate là một phân tử trên con đường chính. Nó đi vào chu trình citric acid của Chương 7 và đi ra thành ba CO₂. Các electron rời đi trên khay, như mọi khi.

Phần nitơ mới là điều lạ. Trong ngọn lửa, một phần nitơ sẽ thành N₂ hoặc một oxide. Trong cơ thể bạn thì hầu như không có N nào đi lối ấy. Nó đi vào với các liên kết đến H và C, và nó rời đi cũng với các liên kết đến H và C. Không ai lấy được năng lượng nào từ nó. Nó chỉ *được chở đi*.

Vậy cả phần còn lại của chương là chuyện vận chuyển: từ tay nào sang tay nào, và với giá bao nhiêu?

## Amino acid nào cũng có bạn sinh đôi {#sec:ure-twins}

Hãy nhìn các cặp trong @fig:ure-pairs-of-partners. Bên trái là một amino acid, bên phải là một oxo acid. Hai bên là cặp sinh đôi. Mọi thứ đều giống nhau, chỉ khác ở một nguyên tử carbon: cạnh nhóm acid, nó mang $\ce{-NH3+}$ và H, hoặc nó mang =O.

::: figure fig:ure-pairs-of-partners {fig=b2-09-pairs-of-partners width=1}
Ba cặp. Bạn đã biết pyruvate từ sự đường phân, còn 2-oxoglutarate và oxaloacetate từ chu trình citric acid. Mỗi nhóm amino chỉ cách một con đường chính đúng một bước.
:::

Chỉ với cây bút chì, bạn tìm ra được bạn sinh đôi của bất kì amino acid nào. Hãy tìm nguyên tử carbon mang cả $\ce{-COO^-}$ lẫn $\ce{-NH3+}$. Tẩy $\ce{-NH3+}$ và H của nguyên tử carbon này đi. Viết =O vào. Mạch bên giữ nguyên.

Bây giờ hãy đặt hai cặp cạnh nhau. Alanine cho nhóm của mình đi và thành pyruvate. 2-Oxoglutarate nhận nhóm ấy và thành glutamate:

$$ \text{alanine} + \text{2-oxoglutarate} \rightleftharpoons \text{pyruvate} + \text{glutamate} $$ {#eq:ure-swap}

::: definition def:ure-transamination (Sự chuyển nhóm amino) {lean="none: tên của một phản ứng"}
Trong **sự chuyển nhóm amino**, một nhóm amino đi từ một amino acid sang một oxo acid. Amino acid thành oxo acid, và oxo acid thành amino acid. Không có ammonia tự do nào được làm ra.
:::

Enzyme làm việc này gọi là *aminotransferase*. Mỗi tế bào có vài loại, cho các amino acid khác nhau [@wikipediatransaminase2026].

Có cú rơi năng lượng nào kéo cuộc trao đổi này không? Hãy đếm các liên kết. Ở cả hai bên của @eq:ure-swap đều có một C=O và một liên kết C-N, trên cùng một kiểu nguyên tử carbon. Không có gì mạnh hình thành, không có gì yếu mất đi. Vậy ta chờ đợi một $\Delta G^{\circ\prime}$ nhỏ, và cuộc trao đổi chạy được cả hai chiều. Chiều nào thì do bốn nồng độ quyết định, như với mọi phản ứng ở gần cân bằng (Chương 2). Điều này có ích. Nếu tế bào có nhiều glutamate và cần alanine, chính enzyme ấy sẽ chạy ngược.

::: figure fig:ure-check-who-is-the-twin {fig=b2-09-check-who-is-the-twin width=1}
Cho câu hỏi bên dưới. Một amino acid và bốn oxo acid.
:::

::: check chk:ure-twin
Hãy nhìn @fig:ure-check-who-is-the-twin. Phân tử trong khung là valine.

1. Chất nào trong A đến D là bạn sinh đôi của nó?
2. Mỗi chất trong ba chất kia sai ở đâu?
3. Valine trao nhóm của mình cho 2-oxoglutarate. Hai phân tử nào đi ra?
4. Bao nhiêu nguyên tử C của valine đã thay đổi?
:::

## Một phụ tá cho tất cả {#sec:ure-one-helper}

Làm sao một NH₂ nhảy được từ phân tử này sang phân tử kia? Nó không nhảy. Hai bên không bao giờ gặp nhau. Một phụ tá nhận nhóm từ bên thứ nhất, giữ lấy, rồi trao cho bên thứ hai.

Phụ tá là một phân tử nhỏ nằm trong enzyme: pyridoxal phosphate. Cơ thể chúng ta làm ra nó từ vitamin B₆. Dụng cụ của nó là một aldehyde, một C=O ở rìa một cái vòng.

::: figure fig:ure-helper-with-an-aldehyde {fig=b2-09-helper-with-an-aldehyde width=1 interactive=change-hands}
Phụ tá lúc tay không và lúc tay đầy. Chỉ một chỗ thay đổi: C=O ở bên trái, $\ce{-CH2-NH3+}$ ở bên phải. Trên trang web, bạn đi qua cuộc trao đổi từng bước một.
:::

Bạn biết một aldehyde và một amine làm gì với nhau. Chúng mất nước và làm thành C=N. Enzyme đưa amino acid đến cạnh phụ tá, rồi bốn việc xảy ra:

1. *Buộc.* N của amino acid và C của aldehyde làm thành một imine. Bây giờ amino acid treo trên phụ tá.
2. *Nới.* Nguyên tử carbon của amino acid trao H của mình đi ở dạng proton. Các electron của liên kết này không ở lại đó. Chúng dời về phía cái vòng, nơi có một nguyên tử nitơ mang điện tích dương và nhận chúng rất tốt.
3. *Dời.* Một proton trở lại, nhưng ở phía *bên kia* của N, đến nguyên tử carbon của phụ tá. Liên kết đôi bây giờ nằm giữa N và nguyên tử carbon của amino acid.
4. *Mở.* Nước mở C=N ra. Nhưng C=N này thuộc về nguyên tử carbon kia. Vì thế =O đến với amino acid cũ, còn N ở lại với phụ tá.

Amino acid đến với một N và ra về với một O. Với phụ tá thì ngược lại. Đó là nửa đầu. Ở nửa sau, một oxo acid mới đến, và bốn bước chạy ngược (@fig:ure-change-hands).

::: figure fig:ure-change-hands {fig=b2-09-change-hands width=1}
Cuộc trao đổi chia làm hai nửa. Bên thứ nhất rời đi trước khi bên thứ hai đến. Cuối cùng, phụ tá trở lại như lúc đầu, nên một phụ tá làm được hết lần này đến lần khác.
:::

Trước khi amino acid đến, phụ tá cũng không rảnh tay. Nó buộc vào chính enzyme, vào nhóm amino ở cuối một lysine, và đây cũng là một C=N [@wikipediapyridoxalphosphate2026]. Vậy bước đầu của cuộc trao đổi là đổi bạn ghép ở một C=N, và như thế nhanh hơn là bắt đầu từ aldehyde trần.

Cái vòng nhận electron của một liên kết mà tự nó sẽ không bao giờ mở. Bạn đã gặp một chỗ như thế ở O2: một nhóm nằm cạnh một nguyên tử carbon và trải rộng điện tích âm ra. Ở đây, cả một cái vòng làm việc đó.

## Trao đổi thì không thả gì ra {#sec:ure-only-a-swap}

Hãy nhìn lại @eq:ure-swap. Cơ thể đã mất bao nhiêu nitơ? Chẳng mất gì. Một nhóm amino trước ở trên alanine, nay ở trên glutamate. Nếu bạn cho mọi amino acid của một bữa ăn đi qua những cuộc trao đổi như thế, phần carbon của chúng sẵn sàng để đốt, còn các nhóm amino đều nằm trên cùng một loại phân tử.

Phân tử ấy là glutamate. Trong phần lớn các cuộc trao đổi này, chính 2-oxoglutarate nhận lấy nhóm amino. Vậy glutamate là *chất thu gom* nitơ. Nhiều loại amino acid đi vào, và một loại tay giữ phần lớn N của chúng.

::: example ex:ure-alanine-books (Khoá sổ của alanine)
Một alanine bị đốt trong gan. Cuối cùng, mỗi nguyên tử C và N của nó ở đâu, và bao nhiêu electron đi đến oxygen?

*Nitơ.* 1 N đi đến 2-oxoglutarate, làm ra glutamate, và kết thúc trong nửa phân tử urea.

*Carbon.* Alanine, $\ce{C3H7NO2}$, thành pyruvate có 3 C. Urea cần một C cho hai N, nên nửa C đi cùng với N của chúng ta. Nó đến ở dạng hydrogencarbonate, và chất này đến từ CO₂. Vậy còn lại 2,5 CO₂.

*Cả phương trình:*

$$ \ce{C3H7NO2 + 3 O2 -> 5/2 CO2 + 5/2 H2O + 1/2 CO(NH2)2} $$ {#eq:ure-alanine}

*Electron.* 3 O₂ nhận $3 \times 4 = 12$ electron, tức sáu cặp. Pyruvate cho năm cặp trong số đó (Chương 7: bốn NADH và một FADH₂). Cặp thứ sáu là mới. Bạn sẽ tìm thấy nó ở @sec:ure-set-free.

*Kiểm tra.* Đếm O bên trái: $2 + 6 = 8$. Bên phải: $5 + 2{,}5 + 0{,}5 = 8$. Đếm H: bên trái 7, bên phải $5 + 2 = 7$.
:::

## Bước duy nhất thả ammonia ra {#sec:ure-set-free}

Phải có một chỗ nào đó để nhóm này rời ra. Chỗ chính là một enzyme trong ti thể của gan, glutamate dehydrogenase:

$$ \text{glutamate} + \ce{NAD+} + \ce{H2O} \rightleftharpoons \text{2-oxoglutarate} + \ce{NH4+} + \text{NADH} + \ce{H+} $$ {#eq:ure-set-free}

::: figure fig:ure-ammonia-set-free {fig=b2-09-ammonia-set-free width=1}
Glutamate mất hai electron cho một cái khay, và liên kết C-N của nó thành C=N. Rồi nước mở nó ra. Chất nhận 2-oxoglutarate lại rảnh tay cho nhóm kế tiếp.
:::

Đây không phải là trao đổi. Hai electron rời nguyên tử carbon và lên NAD⁺, và đó chính là cặp thứ sáu của @ex:ure-alanine-books. Trước hết C-N thành C=N, rồi nước biến nó thành C=O. Vẫn là imine như trước, và lần này N rời ra ở dạng ammonium. Ở động vật có vú, phản ứng chủ yếu chạy theo chiều này [@wikipediaglutamatedehydrogenase2026].

Hãy nhìn tổng của hai phản ứng. Một lần trao đổi và một lần thả ra cùng nhau biến alanine thành pyruvate và ammonium, và lần nào 2-oxoglutarate cũng trở về. Nó chạy đi chạy lại như một con thoi. Vài phân tử của nó phục vụ được toàn bộ nitơ của một ngày.

Bây giờ đã có ammonia tự do. Nó phải đi khỏi đây, và đi cho nhanh.
