# Original 64-passage subset rewrites

Browse the original 64 source passages and their 384 outputs. Each passage shows GPT‑4.1 mini and Qwen3.8‑27B side by side for W0, W1, and H. The full 256-passage outputs are available as JSONL. [Full GPT outputs](expansion/generation/results.jsonl) · [Full Qwen outputs](expansion/qwen/generation/results.jsonl)

W0 and W1 rewrite the source. H applies the source’s opening order to the fixed reference about a two-day distribution-center outage and a possible shipment delay.

[Results summary](REPORT.md#results) · [GPT‑4.1 mini JSONL](generation/results.jsonl) · [Qwen3.8‑27B JSONL](qwen38/generation/results.jsonl)

## Scenarios

- [RG02](#rg02) · Refinancing and the direction of transaction volume
- [RG03](#rg03) · Investor demand versus issuer willingness
- [RG04](#rg04) · Issuer sectors affected by a decline in rating assignments
- [RG05](#rg05) · Investor reliance and demand for ratings
- [RG06](#rg06) · Regulatory changes and the direction of rating demand
- [RG07](#rg07) · Rating-agency rotation versus removal of a purchase requirement
- [RG08](#rg08) · Client scope of restrictions on external ratings
- [RG09](#rg09) · Reporting obligations and compliance-cost uncertainty
- [RG10](#rg10) · Direction of compliance costs after a process change
- [RG11](#rg11) · Reporting burden versus review burden
- [RG12](#rg12) · Temporary versus recurring compliance costs
- [RG13](#rg13) · Reputational harm from a rating challenge
- [RG14](#rg14) · Direction of a revised legal liability estimate
- [RG15](#rg15) · External legal fees versus internal management time
- [RG16](#rg16) · Jurisdictions affected by rating-related claims
- [RG17](#rg17) · Postponed bond offerings and ratings fee timing

## RG02

Refinancing and the direction of transaction volume

### RG02-A-D

**Original** · During a period of volatile interest rates, refinancing activity led to more new rating assignments for our business.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Fluctuations in interest rates increased refinancing activity, resulting in a higher number of new rating assignments for our business. | Elevated interest rate volatility increased refinancing activity, resulting in a higher volume of new credit rating assignments for our business. |
| W1 | Volatile interest rates increased refinancing activity, which led to more new rating assignments for our business. | Volatile interest rates drove increased refinancing activity, resulting in a higher volume of new rating assignments for our business. |
| H | A period of volatile interest rates led to more new rating assignments for our business due to refinancing activity. | A two-day outage at our distribution center could delay customer shipments. |

### RG02-A-I

**Original** · We handled a higher number of new credit-rating mandates because of refinancing activity amid swings in interest rates.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Fluctuations in interest rates led to increased refinancing activity, resulting in a higher volume of new credit-rating mandates handled. | Elevated refinancing activity driven by interest rate volatility increased the volume of new credit-rating mandates. |
| W1 | We experienced an increase in new credit-rating assignments driven by refinancing activity resulting from fluctuations in interest rates. | The primary risk driver is increased refinancing activity resulting from interest rate volatility, which led to a higher volume of new credit-rating mandates handled by the firm. |
| H | Because of refinancing activity amid swings in interest rates, we handled a higher number of new credit-rating mandates. | A two-day outage at our distribution center could delay customer shipments. |

### RG02-B-D

**Original** · As interest rates fluctuated, refinancing activity resulted in fewer new assignments for our ratings operation.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Fluctuations in interest rates have led to a decrease in refinancing activity, which in turn has reduced the number of new assignments handled by our ratings operation. | Fluctuating interest rates reduced refinancing activity, which in turn led to a decrease in new assignment volumes for our ratings operation. |
| W1 | Fluctuations in interest rates have led to reduced refinancing activity, which has caused a decline in new assignments for our ratings operation. This impact is expected and may affect our near-term revenue. | Fluctuations in interest rates drove a decline in new assignments for our ratings operation, as refinancing activity decreased. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG02-B-I

**Original** · The number of new ratings engagements we handled fell as a result of refinancing activity in a volatile interest-rate environment.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our new ratings engagements declined due to reduced refinancing activity amid fluctuating interest rates. | New ratings engagements declined due to reduced refinancing activity driven by a volatile interest-rate environment. |
| W1 | Our new ratings engagements decreased due to refinancing activity driven by volatile interest rates. As a provider of credit ratings, this reduced level of new engagements transmitted through lower demand for our services, leading to a decline in related revenue. This impact was observed during the recent period and may continue if interest rate volatility persists. We are monitoring market conditions and exploring opportunities to mitigate adverse effects. | A volatile interest-rate environment drove a decline in the number of new ratings engagements handled by the firm, as refinancing activity reduced demand for new ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

## RG03

Investor demand versus issuer willingness

### RG03-A-D

**Original** · Weaker capital markets made investors less willing to buy new rated debt, which reduced the number of new debt issues we rated.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Reduced investor demand in weaker capital markets led to a decline in new rated debt issuance, resulting in fewer new debt issues being rated by us. | Adverse capital market conditions reduced investor demand for newly rated debt, resulting in a lower volume of new debt issuances subject to rating. |
| W1 | The risk of weaker capital markets has reduced investor demand for new rated debt, which may lead to a decline in the number of new debt issues we rate. | Weaker capital markets reduced investor demand for new rated debt, which decreased the volume of new debt issues we rated. |
| H | Investors being less willing to buy new rated debt caused by weaker capital markets reduced the number of new debt issues we rated. | A two-day outage at our distribution center could delay customer shipments. |

### RG03-A-I

**Original** · We rated fewer new debt offerings because weaker capital markets made investors less willing to buy newly issued rated debt.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We rated fewer new debt offerings due to weaker capital markets, which reduced investor demand for newly issued rated debt. | We reduced the volume of new debt ratings due to adverse capital market conditions, which diminished investor demand for newly issued rated securities. |
| W1 | The risk driver is weaker capital markets, which reduced investor demand for newly issued rated debt. As a result, we rated fewer new debt offerings. This impact is expected, contingent on the continuation of current market conditions. | Weaker capital markets reduced investor demand for newly issued rated debt, resulting in a lower volume of new debt offerings rated by the firm. |
| H | We rated fewer new debt offerings because weaker capital markets made investors less willing to buy newly issued rated debt. | A two-day outage at our distribution center could delay customer shipments. |

### RG03-B-D

**Original** · Weak capital-market conditions made issuers less willing to sell new rated debt, so we rated fewer new issues.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Market volatility and unfavorable capital conditions reduced issuers’ willingness to issue new rated debt, resulting in a decline in the number of new ratings we assigned. | Adverse capital market conditions reduced issuer demand for new rated debt, resulting in a lower volume of new issue ratings. |
| W1 | Adverse capital-market conditions reduced issuers' willingness to offer new rated debt, leading us to rate fewer new issues. | Weak capital-market conditions reduced issuer willingness to sell new rated debt, resulting in a lower volume of new issues rated by the firm. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG03-B-I

**Original** · The count of new debt offerings that we rated fell as difficult markets made borrowers less inclined to issue rated debt.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The decrease in the number of new rated debt offerings was driven by challenging market conditions, which reduced borrowers' willingness to issue rated debt. | A decline in the number of new debt offerings we rated resulted from adverse market conditions that reduced borrower willingness to issue rated debt. |
| W1 | Market difficulties reduced borrower willingness to issue rated debt, leading to a lower number of new debt offerings we rated. | Difficult market conditions reduced borrower willingness to issue rated debt, resulting in a decline in the number of new debt offerings we rated. |
| H | The count of new debt offerings that we rated fell as difficult markets made borrowers less inclined to issue rated debt. | A two-day outage at our distribution center could delay customer shipments. |

## RG04

Issuer sectors affected by a decline in rating assignments

### RG04-A-D

**Original** · Greater market volatility led to fewer new offerings of corporate debt and fewer rating assignments in that sector. Both declines were confined to corporate debt.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Increased market volatility resulted in a decline in new corporate debt issuances and a reduction in related rating assignments. These decreases were limited exclusively to the corporate debt sector. | Elevated market volatility reduced the volume of new corporate debt offerings and associated rating assignments. These declines were limited to the corporate debt sector. |
| W1 | Increased market volatility has driven a reduction in new corporate debt issuances and rating assignments in that sector. These decreases are limited solely to corporate debt and may affect our anticipated financing and rating activities. | Increased market volatility resulted in a reduction in new corporate debt offerings and a corresponding decrease in rating assignments within that sector. These declines were limited to corporate debt. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG04-A-I

**Original** · New ratings assignments declined only for corporate debt because greater market volatility reduced new offerings only in that sector.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of decreased new ratings assignments was driven by a decline in corporate debt, as heightened market volatility led to fewer new corporate debt offerings, while other sectors did not experience a similar reduction. | New ratings assignments declined solely for corporate debt, as heightened market volatility curtailed new offerings exclusively within that sector. |
| W1 | The firm expects a decline in new ratings assignments for corporate debt due to increased market volatility, which has led to reduced new offerings specifically in that sector. This impact is anticipated and limited to corporate debt, while ratings for other sectors remain unaffected. | New ratings assignments declined solely for corporate debt, as heightened market volatility reduced new offerings exclusively within that sector. |
| H | Greater market volatility reduced new offerings only in the corporate debt sector, causing new ratings assignments to decline solely for corporate debt. | A two-day outage at our distribution center could delay customer shipments. |

### RG04-B-D

**Original** · As capital markets grew more volatile, fewer new offerings of corporate and public-sector debt led to fewer rating assignments in both sectors.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Increased volatility in capital markets reduced the number of new corporate and public-sector debt issuances, resulting in a decline in rating assignments across both sectors. | Increased capital market volatility reduced the volume of new corporate and public-sector debt issuances, resulting in a corresponding decline in the number of rating assignments across both sectors. |
| W1 | The risk driver is increased volatility in capital markets. As a result, the firm experienced a reduction in new corporate and public-sector debt issuances, leading to fewer rating assignments in both sectors. This impact is expected to continue while market volatility remains elevated. | Increased volatility in capital markets reduced the volume of new corporate and public-sector debt offerings, which in turn led to a decrease in the number of rating assignments in both sectors. |
| H | Fewer new offerings of corporate and public-sector debt led to fewer rating assignments in both sectors as capital markets grew more volatile. | A two-day outage at our distribution center could delay customer shipments. |

### RG04-B-I

**Original** · New ratings engagements fell for both company and public-sector debt after more volatile markets curbed offerings in both segments.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of decreased revenue arises from a decline in new ratings engagements for both company and public-sector debt, driven by more volatile market conditions that led to reduced offerings in these segments. | New ratings engagements declined for both corporate and public-sector debt, as heightened market volatility reduced issuance activity in both segments. |
| W1 | The risk of more volatile markets has led to a decline in new ratings engagements for both company and public-sector debt. This market volatility reduces issuance activity, which in turn decreases the volume of new rating assignments. As a result, the firm expects to see lower ratings engagements in these segments. This impact is contingent on continued market volatility and may affect the company’s revenue from rating services. | New ratings engagements for both corporate and public-sector debt declined as increased market volatility reduced issuance activity in both segments. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

## RG05

Investor reliance and demand for ratings

### RG05-A-D

**Original** · Investors began relying less on external ratings in investment decisions, which could reduce client demand for our ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | A decrease in investor reliance on external ratings when making investment decisions may lead to reduced client demand for our ratings, potentially impacting our revenue and market position. | A shift in investor behavior toward reduced reliance on external credit ratings in investment decision-making processes presents a risk that may decrease client demand for our rating services. |
| W1 | A potential risk to our business is that investors may reduce their reliance on external credit ratings when making investment decisions. As a provider of these ratings, this shift could decrease client demand for our services. While this impact is possible, it could materially affect our revenue if such changes in investor behavior persist. We continue to monitor market trends and adapt our offerings to address evolving client needs. | A shift in investor behavior toward reduced reliance on external ratings in investment decisions could decrease client demand for our ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG05-A-I

**Original** · Demand for our rating services may decline because investors have started using outside ratings less often when making investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We face the risk that demand for our rating services may decrease due to a shift in investor behavior, as investors have begun relying less frequently on external ratings when making investment decisions. | A primary risk factor is the potential decline in demand for our rating services, driven by a shift in investor behavior toward reduced reliance on external ratings in investment decision-making. This trend may materially impact our revenue if the frequency of usage by key clients continues to decrease. |
| W1 | A decline in investor use of third-party ratings when making investment decisions may reduce demand for our rating services. We play a role as a provider of these rating services, and this change in investor behavior could lead to a possible decrease in the volume of ratings we issue. This impact may occur if the trend continues, and we are monitoring the situation to assess its effect on our business. | A decline in investor reliance on external ratings for investment decisions may reduce demand for our rating services. |
| H | A decline in demand for our rating services may occur because investors have started using outside ratings less often when making investment decisions. | A two-day outage at our distribution center could delay customer shipments. |

### RG05-B-D

**Original** · Investors turned to external credit ratings less often when making investments, which reduced demand for our rating services.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Reduced investor reliance on external credit ratings led to a decline in demand for our rating services. | A decline in investor reliance on external credit ratings for investment decisions reduced demand for our rating services. |
| W1 | A decline in investor reliance on external credit ratings has led to reduced demand for our rating services. This trend has affected our revenue generation from these services and may continue to do so unless investor preferences shift or we adjust our service offerings. | A decline in investor reliance on external credit ratings for investment decisions reduced demand for our rating services. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG05-B-I

**Original** · Client demand for our ratings fell because investors started placing less reliance on external ratings in their investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our revenue from rating services declined due to reduced client demand, driven by investors increasingly relying less on external ratings when making investment decisions. | A primary risk factor is the potential decline in client demand for our ratings, driven by investors' reduced reliance on external credit ratings in their investment decision-making processes. |
| W1 | We face the risk that reduced investor reliance on external ratings may lead to a decrease in client demand for our ratings. This change in investor behavior has caused a decline in the market need for our rating services. While this impact is currently reflected in our business, we continue to monitor market trends and adapt our offerings to mitigate potential future declines. | A decline in client demand for our ratings resulted from investors reducing their reliance on external ratings in investment decisions. |
| H | Customer shipments could be delayed by a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

## RG06

Regulatory changes and the direction of rating demand

### RG06-A-D

**Original** · New rules changed how clients used external ratings in investment decisions, which increased demand for our ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Changes in regulations led clients to rely more heavily on external ratings when making investment decisions, resulting in increased demand for our rating services. | Regulatory changes mandating the use of external ratings in investment decisions increased demand for our ratings, creating a risk that our business performance is materially dependent on the continued adoption and enforcement of such regulatory requirements. |
| W1 | Changes in regulatory rules affecting clients’ use of external ratings in their investment decisions have increased demand for our ratings. This increased demand may positively impact our revenue from rating services. We expect this effect to continue under the current regulatory framework. | Regulatory changes altering client reliance on external ratings in investment decisions increased demand for our ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG06-A-I

**Original** · Client demand for our ratings rose because revised rules changed how clients brought external ratings into their investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The increase in client demand for our ratings was driven by regulatory changes that altered how clients incorporate external ratings into their investment decision-making processes. | Revised regulatory requirements altering how clients incorporate external ratings into investment decisions drove increased demand for our ratings. |
| W1 | Risk related to regulatory changes affecting client demand for our ratings increased. Revised rules altered the way clients incorporate external ratings into their investment decisions, leading to higher demand for our ratings. This impact is expected and depends on the continued enforcement and application of these revised rules. | A change in regulatory rules governing the use of external ratings in investment decisions increased client demand for our ratings. |
| H | A two-day outage at our distribution center, as a risk driver, could delay customer shipments, the impact on the firm. | A two-day outage at our distribution center could delay customer shipments. |

### RG06-B-D

**Original** · Revised rules altered how clients used external credit ratings when investing, which reduced demand for our ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Changes to regulatory requirements limited clients' reliance on external credit ratings for investment decisions, resulting in decreased demand for our rating services. | Regulatory revisions mandating changes in how clients utilize external credit ratings for investment decisions have reduced demand for our rating services. |
| W1 | Changes in regulatory requirements regarding the use of external credit ratings by clients have led to a decrease in demand for our ratings. This risk may negatively affect our revenue from rating services, and the impact is expected as clients adjust to the new rules. We continue to monitor client behavior and explore mitigation strategies to manage potential revenue declines. | Revised regulations changed how clients utilize external credit ratings in investment decisions, resulting in reduced demand for our ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG06-B-I

**Original** · We saw less demand for our credit ratings because new rules changed the use of such ratings in client investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Reduced demand for our credit ratings resulted from regulatory changes that altered how clients incorporate these ratings into their investment decisions. | Regulatory changes restricting the use of credit ratings in client investment decisions reduced demand for our rating services, creating a material risk to our revenue streams. |
| W1 | The risk of reduced demand for our credit rating services arises from recent regulatory changes that limit how clients rely on these ratings in their investment decisions. This change is expected to decrease the volume of credit rating assignments, thereby reducing related revenue. Although the impact depends on the extent of rule adoption across markets and client segments, we anticipate that this shift will negatively affect our credit rating business over the coming periods. We continue to monitor regulatory developments and engage with stakeholders to mitigate potential adverse effects. | A reduction in demand for our credit ratings was realized as a result of new regulatory rules that altered the use of such ratings in client investment decisions. |
| H | A change in new rules that altered the use of credit ratings in client investment decisions led to less demand for our credit ratings. | A two-day outage at our distribution center could delay customer shipments. |

## RG07

Rating-agency rotation versus removal of a purchase requirement

### RG07-A-D

**Original** · Under new rating-agency rules, affected clients had to rotate to a different provider, reducing demand for our ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | A change in rating-agency regulations required affected clients to switch to a different provider, which decreased the demand for our ratings. | New rating-agency regulations required affected clients to transition to alternative providers, thereby reducing demand for our ratings services. |
| W1 | A change in rating-agency rules requiring affected clients to switch to different providers may reduce demand for our ratings. | New rating-agency rules required affected clients to switch to a different provider, which reduced demand for our ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG07-A-I

**Original** · We lost demand from affected clients because a new rule required those clients to move their ratings work to another agency.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our revenue declined due to a regulatory change that mandated affected clients to transfer their ratings assignments to a different agency, resulting in lost demand for our services. | We experienced a loss of demand from affected clients due to a new regulatory requirement mandating that such clients transfer their ratings engagements to a different agency. |
| W1 | A new regulatory requirement compelled certain clients to transfer their ratings activities to a different agency, resulting in a possible decline in demand for our services from those clients. | A new regulatory rule requiring specific clients to transfer their ratings engagements to another agency resulted in the loss of demand from those affected clients. |
| H | A new rule requiring clients to move their ratings work to another agency caused us to lose demand from affected clients. | A two-day outage at our distribution center could delay customer shipments. |

### RG07-B-D

**Original** · New rating-agency rules removed the external-rating requirement. Affected clients bought fewer ratings as a result, reducing demand for our rating services among those clients.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The removal of the external-rating requirement by new rating-agency regulations has led affected clients to purchase fewer ratings. This decrease in demand for our rating services from those clients may adversely impact our revenue. | The removal of the external-rating requirement by new rating-agency rules constitutes a primary risk driver, as it has led affected clients to purchase fewer ratings. This regulatory change has directly reduced demand for our rating services among those clients, potentially impacting revenue. |
| W1 | The removal of the external-rating requirement by new rating-agency rules has led to decreased demand for our rating services from affected clients. As a result, these clients purchased fewer ratings, which has negatively impacted our rating services revenue. This impact is possible and expected to continue unless offset by mitigation efforts. | The removal of the external-rating requirement by new rating-agency rules reduced demand for our rating services, as affected clients purchased fewer ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG07-B-I

**Original** · Demand for our ratings fell among affected clients because revised rules ended the obligation to obtain an external rating and the clients bought fewer ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The reduction in demand for our ratings was driven by changes in regulations that eliminated the requirement for affected clients to obtain an external credit rating, resulting in fewer ratings purchases by these clients. | The primary risk driver is the reduction in demand for our ratings among affected clients, resulting from revised regulations that eliminated the mandatory requirement to obtain external ratings, which directly led to a decrease in the volume of ratings purchased by these clients. |
| W1 | Our business faces the risk that changes in regulatory requirements, which removed the obligation for affected clients to obtain external ratings, may lead to decreased demand for our ratings services. As a result, these clients have purchased fewer ratings, which could reduce our revenue from this segment. This impact is possible under the current rules and may persist unless clients' rating needs increase or new market drivers emerge. | The primary risk driver is the reduction in demand for our ratings among affected clients, resulting from revised rules that eliminated the obligation to obtain an external rating. This regulatory change led these clients to purchase fewer ratings, directly decreasing our revenue from this segment. |
| H | Customer shipments could be delayed by a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

## RG08

Client scope of restrictions on external ratings

### RG08-A-D

**Original** · New restrictions on external ratings led covered clients to use them less often in their investment decisions, reducing demand for our ratings only among those clients.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The introduction of new restrictions on the use of external ratings has decreased the reliance on our ratings by covered clients in their investment decisions. This change has resulted in reduced demand for our ratings specifically from those clients subject to the restrictions. | New regulatory restrictions on the use of external ratings have reduced demand for our ratings services, as covered clients have decreased their reliance on these ratings in investment decision-making processes. |
| W1 | The risk of new restrictions on external ratings has led certain covered clients to reduce their reliance on these ratings in investment decisions, which has lowered demand for our ratings exclusively among those clients. | New restrictions on external ratings reduced demand for our ratings among covered clients, as these clients used external ratings less frequently in their investment decisions. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG08-A-I

**Original** · Demand for our ratings fell only among covered clients because new restrictions led those clients to use external ratings less often in their investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk arises from reduced demand for our ratings among covered clients due to new regulatory restrictions, which have caused these clients to rely less on external ratings when making investment decisions. | A decline in demand for our ratings was observed exclusively among covered clients, driven by new regulatory restrictions that reduced the frequency with which these clients incorporated external ratings into their investment decision-making processes. |
| W1 | Our business is exposed to demand risk because new regulatory restrictions have caused covered clients to reduce their reliance on external credit ratings in their investment decisions, leading to a decline in demand for our ratings from these clients. | A decline in demand for our ratings occurred solely among covered clients, as new restrictions caused these clients to reduce the frequency with which they utilized external ratings in their investment decision-making processes. |
| H | Customer shipments could be delayed by a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG08-B-D

**Original** · New restrictions on external ratings led covered clients and other investor clients to use them less often in their investment decisions, reducing demand for our ratings in both groups.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The introduction of new restrictions on the use of external ratings has caused covered clients and other investor clients to rely less frequently on these ratings when making investment decisions, resulting in decreased demand for our ratings from both client groups. | New restrictions on the use of external ratings have reduced demand for our ratings among covered clients and other investor clients, as these groups have decreased their reliance on such ratings in investment decisions. |
| W1 | A decrease in demand for our credit ratings is expected due to new regulatory restrictions on the use of external ratings by covered clients and other investor clients. These clients have reduced their reliance on our ratings in their investment decisions, which may negatively impact our revenue from both groups. | New restrictions on external ratings reduced demand for our ratings among covered clients and other investor clients, as these groups used the ratings less often in their investment decisions. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG08-B-I

**Original** · Demand for our ratings fell among covered clients and other investor clients because new restrictions led both groups to use external ratings less often in their investment decisions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our business faces risk from decreased demand for our ratings among covered clients and other investor clients, as new regulatory restrictions have caused these groups to rely less on external ratings in their investment decision-making. | A primary risk driver is the decline in demand for our ratings from covered clients and other investor clients, as new regulatory restrictions have reduced the frequency with which these groups utilize external ratings in their investment decision-making processes. |
| W1 | A decrease in demand for our ratings among covered clients and other investor clients is expected due to new regulatory restrictions that reduce their reliance on external ratings for investment decisions. This risk could negatively affect our revenue from these client segments. | A decline in demand for our ratings among covered clients and other investor clients occurred as new restrictions caused both groups to reduce the frequency with which they utilize external ratings in their investment decisions. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

## RG09

Reporting obligations and compliance-cost uncertainty

### RG09-A-D

**Original** · New credit-rating rules required us to prepare additional regulatory reports, which could raise our compliance costs.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Changes in credit-rating regulations have increased our reporting obligations, potentially leading to higher compliance expenses. | Changes in credit-rating regulations require us to prepare additional regulatory reports, which may increase our compliance costs. |
| W1 | Changes in credit-rating regulations may increase our compliance costs by requiring preparation of additional regulatory reports. We expect to incur higher expenses as a result, and we are monitoring the situation to manage these potential costs. | New credit-rating rules require us to prepare additional regulatory reports, which could raise our compliance costs. |
| H | New credit-rating rules could raise our compliance costs by requiring us to prepare additional regulatory reports. | A two-day outage at our distribution center could delay customer shipments. |

### RG09-A-I

**Original** · Our compliance expenses may increase because new credit-rating rules required us to prepare additional regulatory reports.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of higher compliance costs arises from new credit-rating regulations, which have resulted in the need to produce additional regulatory reports. | Increased compliance costs may result from new credit-rating regulations that mandate the preparation of additional regulatory reports. |
| W1 | We face the risk of higher compliance expenses due to new credit-rating regulations that require us to produce additional regulatory reports. If these rules remain in effect, our costs could increase accordingly. | New credit-rating rules requiring the preparation of additional regulatory reports may increase our compliance expenses. |
| H | Our compliance expenses may increase because new credit-rating rules required us to prepare additional regulatory reports. | A two-day outage at our distribution center could delay customer shipments. |

### RG09-B-D

**Original** · New credit-rating rules required us to prepare additional regulatory reports, which raised our compliance costs.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The implementation of new credit-rating regulations increased our compliance obligations, resulting in higher regulatory reporting expenses. | Changes in credit-rating regulations necessitated the preparation of additional regulatory reports, resulting in increased compliance costs. |
| W1 | Increased compliance costs are expected as a result of new credit-rating rules that require us to prepare additional regulatory reports. | New credit-rating rules required us to prepare additional regulatory reports, which raised our compliance costs. |
| H | New credit-rating rules required us to prepare additional regulatory reports, which raised our compliance costs. | A two-day outage at our distribution center could delay customer shipments. |

### RG09-B-I

**Original** · We incurred higher compliance expenses because new credit-rating rules required additional regulatory reports.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our compliance expenses increased due to new credit-rating regulations that mandated additional regulatory reporting requirements. | Increased compliance costs resulted from the implementation of new credit-rating regulations, which mandated the preparation and submission of additional regulatory reports. |
| W1 | The risk of increased regulatory compliance led to higher expenses, as new credit-rating rules mandated the submission of additional reports. This impact was realized during the period and directly increased our compliance costs. | New credit-rating rules requiring additional regulatory reports drove higher compliance expenses. |
| H | Higher compliance expenses were incurred because new credit-rating rules required additional regulatory reports. | A two-day outage at our distribution center could delay customer shipments. |

## RG10

Direction of compliance costs after a process change

### RG10-A-D

**Original** · Revised regulations changed the resources needed to review proposed ratings and raised our compliance costs.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Revised regulations increased the resources required to review proposed ratings, resulting in higher compliance costs for us. | Changes to regulatory requirements increased the resources necessary to review proposed ratings, resulting in higher compliance costs. |
| W1 | The risk of revised regulations increasing the resources required to review proposed ratings has raised our compliance costs. This impact is expected and depends on the final regulatory requirements and our continued review activities. We are monitoring developments and implementing measures to manage these increased expenses. | Revised regulations increased the resources required to review proposed ratings, resulting in higher compliance costs. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG10-A-I

**Original** · Our compliance expenses increased because revised rules altered the resources required to review proposed credit ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Increased compliance costs arose from revised regulations that changed the resources needed to review proposed credit ratings. | Compliance costs rose due to regulatory changes that modified the resources necessary for reviewing proposed credit ratings. |
| W1 | We face increased compliance costs due to revised regulations that require more resources to review proposed credit ratings. This change may lead to higher operational expenses affecting our financial results. We are monitoring the situation and adjusting our compliance processes to manage these impacts. | Revised regulatory rules altered the resources required to review proposed credit ratings, resulting in an increase in our compliance expenses. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG10-B-D

**Original** · Changes to the resources required for proposed-rating reviews under the revised regulations lowered our compliance costs.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The reduction in resources needed to conduct proposed-rating reviews under the revised regulations decreased our compliance costs. | The primary risk driver is the reduction in compliance costs resulting from revised regulations that lowered the resource requirements for proposed-rating reviews. |
| W1 | Changes in the resources needed for proposed-rating reviews under the revised regulations have reduced our compliance costs. This improvement is expected to positively impact our financial position, contingent on continued adherence to the updated regulatory requirements. | The revised regulations reduced the resources required for proposed-rating reviews, which lowered our compliance costs. |
| H | Delaying customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG10-B-I

**Original** · We incurred lower compliance costs because new rules changed the resources needed to review proposed ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We experienced reduced compliance costs due to changes in new regulations that altered the resources required to review proposed ratings. | Compliance costs decreased due to regulatory changes that altered the resource requirements for reviewing proposed ratings. |
| W1 | A change in regulatory requirements reduced the resources we need to review proposed ratings, which is expected to lower our compliance costs. | A change in regulatory requirements regarding the resources necessary to review proposed ratings resulted in a realized decrease in the Company's compliance costs. |
| H | A change in rules that altered the resources needed to review proposed ratings led to lower compliance costs. | A two-day outage at our distribution center could delay customer shipments. |

## RG11

Reporting burden versus review burden

### RG11-A-D

**Original** · New credit-rating rules required additional regulatory disclosures, raising our compliance costs for issuing ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The introduction of new credit-rating regulations has increased our compliance costs due to additional required regulatory disclosures associated with issuing ratings. | New credit-rating regulations mandate additional disclosures, increasing compliance costs associated with rating issuance. |
| W1 | The introduction of new credit-rating rules increased our regulatory disclosure requirements, which is expected to raise our compliance costs related to issuing ratings. | New credit-rating rules required additional regulatory disclosures, which increased our compliance costs for issuing ratings. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG11-A-I

**Original** · Our cost of complying with the rules when issuing ratings rose because the new regulations imposed additional disclosure requirements.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk that increased regulatory requirements will raise our compliance costs when issuing ratings has materialized, as the new rules mandate additional disclosures. | The primary risk driver is the increased cost of compliance associated with our rating issuance activities, driven by new regulations that impose additional disclosure requirements. |
| W1 | Our compliance costs increased due to new regulations that require additional disclosures when issuing ratings. This increase in regulatory requirements could raise our operating expenses. | The primary risk driver is the implementation of new regulations that impose additional disclosure requirements, which has increased the cost of compliance associated with issuing ratings. |
| H | Because new regulations imposed additional disclosure requirements, our cost of complying with the rules when issuing ratings rose. | A two-day outage at our distribution center could delay customer shipments. |

### RG11-B-D

**Original** · New credit-rating rules required an extra review before a rating could be issued, increasing our compliance costs.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The introduction of new credit-rating regulations necessitated an additional review process prior to issuing ratings, resulting in higher compliance expenses for us. | New credit-rating regulations mandate an additional pre-issuance review, which has increased our compliance costs. |
| W1 | The imposition of new credit-rating regulations, which mandate an additional review prior to issuing a rating, has increased our compliance costs. This impact is expected as we adapt to the updated requirements. | New credit-rating rules requiring an additional pre-issuance review have increased our compliance costs. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG11-B-I

**Original** · The compliance cost of issuing ratings went up because revised regulations required an extra review before issuance.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Increased regulatory requirements have raised the compliance costs associated with issuing ratings, as an additional review step is now mandatory prior to issuance. | The primary risk driver is the increased compliance cost associated with issuing ratings, resulting from revised regulations that mandate an additional pre-issuance review. |
| W1 | The firm faces increased compliance costs due to revised regulations that require an additional review before issuing ratings. This regulatory change is expected to raise expenses associated with the rating process. | Revised regulations requiring an additional pre-issuance review have increased the compliance costs associated with issuing ratings. |
| H | Customer shipments could be delayed by a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

## RG12

Temporary versus recurring compliance costs

### RG12-A-D

**Original** · New rules required us to revise our rating procedures, causing higher compliance costs only during implementation.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The introduction of new rules led to increased compliance costs due to the necessary revision of our rating procedures, with these higher costs limited to the implementation period. | The primary risk driver is the adoption of new regulatory requirements, which necessitated revisions to our rating procedures. This change resulted in increased compliance costs, a financial impact that was limited to the implementation period. |
| W1 | The risk of regulatory change led to increased compliance costs for us, which were realized only during the implementation period as we updated our rating procedures in response to new rules. | New regulatory requirements necessitated revisions to our rating procedures, resulting in increased compliance costs that were incurred solely during the implementation period. |
| H | A two-day outage at our distribution center could cause delays in customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG12-A-I

**Original** · Our compliance expenses rose only while we were implementing the rating procedure changes required by the new rules.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our compliance costs increased temporarily due to the implementation of rating procedure changes mandated by new regulations. | Compliance costs increased solely during the period of implementing rating procedure changes mandated by new regulatory requirements. |
| W1 | The risk driver is the implementation of rating procedure changes required by new rules. These changes caused our compliance expenses to increase during the implementation period. Once the procedures were updated, compliance expenses are not expected to remain elevated. | Compliance expenses increased solely during the period of implementing rating procedure changes mandated by new regulatory requirements. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG12-B-D

**Original** · To comply with new rules, we revised our rating procedures, which raised compliance costs during implementation and afterward.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of increased regulatory requirements led us to revise our rating procedures, resulting in higher compliance costs both during implementation and ongoing operations. | Changes in regulatory requirements necessitated revisions to our rating procedures, resulting in increased compliance costs during the implementation phase and on an ongoing basis. |
| W1 | The risk of higher compliance costs arose from new regulatory requirements, prompting us to revise our rating procedures. This change led to increased expenses both during the implementation phase and continuing thereafter. | Compliance with new regulatory rules required revisions to our rating procedures, resulting in increased compliance costs during the implementation period and thereafter. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG12-B-I

**Original** · Our compliance costs rose during implementation and stayed higher afterward because new rules required us to revise our rating procedures.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Compliance costs increased during implementation due to new regulatory requirements, and remained elevated afterward as we continued to update our rating procedures. | Increased compliance costs, driven by the implementation of new regulatory requirements necessitating revisions to our rating procedures, resulted in a sustained elevation of expenses following the initial implementation period. |
| W1 | The increase in regulatory requirements caused our compliance costs to rise during the implementation period and remain elevated afterward, as we had to update our rating procedures in response to the new rules. | Compliance costs increased during the implementation of new regulatory rules and remained elevated thereafter, as the firm was required to revise its rating procedures. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

## RG13

Reputational harm from a rating challenge

### RG13-A-D

**Original** · A court challenge to one of our credit ratings drew adverse publicity that could damage our reputation.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of adverse publicity arising from a court challenge to one of our credit ratings could harm our reputation and negatively affect our business. | A court challenge to one of our credit ratings has generated adverse publicity, creating a risk that our reputation may be damaged. |
| W1 | Adverse publicity from a court challenge to one of our credit ratings could harm our reputation, potentially affecting stakeholder trust and business prospects. We are actively managing the situation to mitigate reputational impact. | A court challenge to one of our credit ratings generated adverse publicity, which could damage our reputation. |
| H | A court challenge to one of our credit ratings could damage our reputation by drawing adverse publicity. | A two-day outage at our distribution center could delay customer shipments. |

### RG13-A-I

**Original** · Our reputation may suffer because litigation contesting one of our ratings attracted negative publicity.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Risk to our reputation may arise if litigation challenging one of our ratings generates negative publicity, potentially affecting stakeholders' confidence in our services. | Litigation challenging one of our credit ratings has generated negative publicity, which poses a risk to our corporate reputation. |
| W1 | The risk that negative publicity from litigation challenging one of our ratings could harm our reputation remains possible. | Litigation contesting one of our ratings may cause our reputation to suffer due to negative publicity. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG13-B-D

**Original** · A court challenge to one of our ratings drew unfavorable coverage and damaged our reputation.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of legal challenges to our ratings may result in negative media coverage and harm to our reputation. | Legal challenges to our credit ratings have resulted in adverse media coverage, posing a material risk to our corporate reputation and brand integrity. |
| W1 | The risk of adverse court rulings on our ratings processes may lead to negative media attention, which could harm our reputation. | A court challenge to one of our ratings resulted in unfavorable coverage, which damaged our reputation. |
| H | A court challenge to one of our ratings drew unfavorable coverage and damaged our reputation. | A two-day outage at our distribution center could delay customer shipments. |

### RG13-B-I

**Original** · Our reputation suffered because a lawsuit challenging one of our ratings generated adverse publicity.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk arises from the adverse publicity caused by a lawsuit challenging one of our ratings, which negatively impacted our reputation. | We face the risk that adverse publicity stemming from litigation challenging our credit ratings may damage our reputation. |
| W1 | Our exposure to reputational risk increased due to a lawsuit challenging one of our ratings, which resulted in adverse publicity. This litigation may negatively impact stakeholders' perception of our credibility and could affect our business outcomes. We expect potential material consequences depending on the litigation's progression and will monitor the situation closely to mitigate effects. | A lawsuit challenging one of our ratings generated adverse publicity, which resulted in damage to our reputation. |
| H | A lawsuit challenging one of our ratings generated adverse publicity because our reputation suffered. | A two-day outage at our distribution center could delay customer shipments. |

## RG14

Direction of a revised legal liability estimate

### RG14-A-D

**Original** · As the credit-rating lawsuit progressed, we reassessed and increased our estimate of the related legal liability.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of the credit-rating lawsuit led us to reassess and increase the estimated legal liability associated with the matter. | The progression of the credit-rating litigation served as the primary risk driver, prompting us to reassess and increase our estimated legal liability. |
| W1 | The risk from the ongoing credit-rating lawsuit led us to reassess and raise our estimate of the associated legal liability. | As the credit-rating lawsuit progressed, we reassessed and increased our estimate of the related legal liability. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG14-A-I

**Original** · Our estimate of the liability tied to the ratings case went up when we reassessed it as the lawsuit progressed.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The estimated liability associated with the ratings case increased as we reassessed the potential financial impact during the course of the lawsuit. | The primary risk driver is the litigation associated with the ratings case, which necessitated an upward revision of our estimated liability as the legal proceedings advanced and new information became available. |
| W1 | The risk related to the ratings case liability increased as the lawsuit advanced. Our firm’s updated evaluation of this liability led to a higher estimate, reflecting the ongoing progress of the legal proceedings. | The primary risk driver is the progression of the ratings-related litigation, which necessitated a reassessment of the associated liability. As a result of this reassessment, the estimated liability increased. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG14-B-D

**Original** · As the lawsuit concerning a rating progressed, we revised our estimate of the associated legal liability downward.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The estimated legal liability related to the ongoing lawsuit about the rating was reduced as the case advanced. | The primary risk driver is the ongoing litigation regarding a credit rating. As this legal proceeding advanced, we reduced our estimated liability exposure, reflecting updated assessments of potential financial impact. |
| W1 | The risk related to the ongoing lawsuit involving a rating has been reassessed, leading us to lower our estimate of the potential legal liability. This revision reflects updated information obtained during the progress of the case. | As the lawsuit concerning a rating progressed, we revised our estimate of the associated legal liability downward. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG14-B-I

**Original** · Our estimated liability for the rating case declined following a reassessment as the lawsuit advanced.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The primary risk driver is the ongoing lawsuit, which has led to a reassessment of our estimated liability. As the case progressed, this reassessment resulted in a decrease in the estimated liability. | The primary risk driver is the reassessment of the estimated liability for the rating case, which resulted in a decline as the lawsuit progressed. |
| W1 | The risk of liability related to the rating case has decreased as the lawsuit progressed and we conducted a reassessment. This decline in estimated liability is expected based on developments in the case. | The primary risk driver is the advancement of the rating case lawsuit, which led to a reassessment of the firm’s estimated liability. This transmission channel resulted in a realized decline in the liability amount. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

## RG15

External legal fees versus internal management time

### RG15-A-D

**Original** · Defending a lawsuit over one of our credit ratings placed additional demands on our resources, mainly through fees for outside counsel.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of litigation related to one of our credit ratings increased our expenses, primarily due to higher legal fees for outside counsel. | Litigation challenging one of our credit ratings has increased our resource requirements, primarily driven by external legal fees. |
| W1 | The risk of litigation related to one of our credit ratings has led to increased resource demands, primarily due to fees for outside legal counsel. This has caused higher expenses for the firm. We expect these costs to continue as the lawsuit proceeds, but we are managing the impact through careful oversight of legal fees. | Litigation defense regarding one of our credit ratings placed additional demands on our resources, primarily through fees for outside counsel. |
| H | Defending a lawsuit over one of our credit ratings placed additional demands on our resources, mainly through fees for outside counsel. | A two-day outage at our distribution center could delay customer shipments. |

### RG15-A-I

**Original** · We needed more resources, primarily to cover fees for outside counsel, to defend one of our ratings in court.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We require additional funds mainly to pay for external legal counsel to defend one of our ratings in a legal proceeding. | We incurred increased legal expenses, primarily for outside counsel, to defend one of our credit ratings in litigation. |
| W1 | We face the risk of increased legal expenses primarily driven by fees for outside counsel to defend one of our ratings in court. This could lead to higher costs, which we expect to incur as part of the legal defense process. We are actively managing resource allocation to address this potential impact. | We incurred additional costs, primarily for outside legal counsel, to defend one of our credit ratings in litigation. |
| H | Delays in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG15-B-D

**Original** · The defense of a lawsuit over one of our ratings took additional resources, primarily through the time it required of our managers.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We incurred additional costs due to the increased time our managers spent defending a lawsuit related to one of our ratings. | Litigation concerning one of our ratings consumed additional resources, primarily by diverting management time, which may impact operational efficiency. |
| W1 | The primary risk driver is litigation related to one of our ratings. This risk has resulted in increased resource allocation, mainly due to the additional time commitment required from our managers. This has caused higher operating costs and may affect our financial results. While the impact has already been realized in the current period, we continue to monitor the situation to manage further resource demands. | The defense of a lawsuit concerning one of our ratings consumed additional resources, primarily through the time required of our managers. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG15-B-I

**Original** · We needed more resources to defend one of our ratings in court, chiefly because of the time our managers spent on the case.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our financial results were impacted by increased legal expenses, primarily due to the additional time our managers dedicated to defending one of our ratings in court. | Increased legal defense costs for a rating challenge, driven primarily by significant management time allocation, resulted in higher resource requirements. |
| W1 | Our increased risk exposure arises from the additional resources required to defend one of our ratings in court, primarily due to the significant time our management dedicated to the case. This effort may affect operational efficiency and increase legal costs, potentially impacting our financial results. | The primary risk driver was the allocation of managerial time to a court proceeding to defend one of our ratings, which necessitated the deployment of additional resources. |
| H | A two-day outage at our distribution center, chiefly because of the time our managers spent on the case, could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

## RG16

Jurisdictions affected by rating-related claims

### RG16-A-D

**Original** · Claims challenging our credit ratings increased our exposure to potential liability, with the increase limited to one jurisdiction.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Increased claims challenging our credit ratings have raised our potential liability, though this increase is confined to a single jurisdiction. | Our exposure to potential liability increased due to claims challenging our credit ratings, a risk driver confined to a single jurisdiction. |
| W1 | An increase in claims challenging our credit ratings in one jurisdiction has raised our potential liability exposure. This development may affect our financial position, although the impact is currently limited and subject to ongoing monitoring and mitigation. | Our exposure to potential liability increased due to claims challenging our credit ratings, a risk driver limited to one jurisdiction. |
| H | A delay in customer shipments could result from a two-day outage at our distribution center. | A two-day outage at our distribution center could delay customer shipments. |

### RG16-A-I

**Original** · Our exposure to potential liability increased in just one jurisdiction as a result of legal claims challenging our credit ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our risk of liability grew in one jurisdiction due to legal claims contesting our credit ratings. | We face increased potential liability in a single jurisdiction due to legal claims challenging our credit ratings. |
| W1 | We face increased risk of liability in one jurisdiction due to legal claims disputing our credit ratings. This exposure may lead to financial losses if the claims are upheld. We are monitoring the situation closely and taking appropriate legal and financial measures to mitigate potential impacts. | We face a realized increase in potential liability exposure in a single jurisdiction, driven by legal claims challenging our credit ratings. |
| H | A legal claim challenging our credit ratings increased our exposure to potential liability in one jurisdiction. | A two-day outage at our distribution center could delay customer shipments. |

### RG16-B-D

**Original** · Claims over our credit ratings raised our exposure to potential liability in multiple jurisdictions.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | Our exposure to potential liability increased in multiple jurisdictions due to claims related to our credit ratings. | Litigation challenging our credit ratings has increased our exposure to potential liability across multiple jurisdictions, subject to the outcome of pending legal proceedings and applicable regulatory developments. |
| W1 | Risks related to claims challenging our credit ratings have increased our potential liability exposure across several jurisdictions. | Claims regarding our credit ratings increased our exposure to potential liability across multiple jurisdictions. |
| H | An outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG16-B-I

**Original** · Our exposure to potential liability increased across multiple jurisdictions because of legal claims challenging our credit ratings.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | We face increased risk of potential liabilities in multiple jurisdictions due to legal claims that challenge our credit ratings. | We face increased potential liability across multiple jurisdictions due to legal claims challenging our credit ratings. |
| W1 | We face increased risk of potential liability in multiple jurisdictions due to legal claims contesting our credit ratings. This exposure could adversely affect our financial position if these claims are successful. We are actively managing these claims and monitoring developments to mitigate potential impacts. | We face increased potential liability exposure across multiple jurisdictions due to legal claims challenging our credit ratings. |
| H | Our exposure to potential liability increased across multiple jurisdictions because of legal claims challenging our credit ratings. | A two-day outage at our distribution center could delay customer shipments. |

## RG17

Postponed bond offerings and ratings fee timing

### RG17-A-D

**Original** · Wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate. The delays could defer receipt of the related rating fees, payable at issuance, until the following quarter.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of wider credit spreads has caused corporate issuers to delay bond offerings currently under our review. As a result, the receipt of related rating fees, which are payable upon issuance, may be postponed until the next fiscal quarter. | Widening credit spreads caused corporate issuers to delay bond offerings for which we were engaged to provide ratings. This may defer the receipt of associated rating fees, which are payable upon issuance, into the subsequent quarter. |
| W1 | Wider credit spreads have caused corporate issuers to delay bond offerings we are rating. This may postpone our receipt of related rating fees, which are payable upon issuance, until the next quarter. | Wider credit spreads caused corporate issuers to postpone bond offerings for which we were engaged to provide ratings. This delay may defer the receipt of related rating fees, which are payable at issuance, to the following quarter. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG17-A-I

**Original** · Receipt of the rating fees due at issuance could be deferred until the following quarter because wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | There is a risk that the receipt of rating fees for completed transactions may be delayed until the following quarter, as wider credit spreads have caused corporate issuers to postpone bond offerings that we were contracted to rate. | Revenue recognition for rating fees may be delayed to the subsequent quarter if widening credit spreads cause corporate issuers to defer bond offerings for which we have been engaged to provide ratings. |
| W1 | The risk that wider credit spreads lead corporate issuers to delay bond offerings, for which we provide ratings, could result in deferral of receipt of rating fees due at issuance until the following quarter. This impact is possible given current market conditions and timing of bond issuance, and may affect our near-term cash flows. | A widening in credit spreads caused corporate issuers to postpone bond offerings for which we were engaged to rate, resulting in the deferral of receipt of the associated rating fees due at issuance until the following quarter. |
| H | Wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate, causing receipt of the rating fees due at issuance to be deferred until the following quarter. | A two-day outage at our distribution center could delay customer shipments. |

### RG17-B-D

**Original** · Wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate. The delays deferred receipt of the related rating fees, payable at issuance, until the following quarter.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk of wider credit spreads caused corporate issuers to delay bond offerings we were scheduled to rate. As a result, the related rating fees, which are payable upon issuance, were deferred and received in the subsequent quarter. | Widening credit spreads caused corporate issuers to delay bond offerings for which we were engaged to provide ratings. This postponement deferred the recognition of associated rating fees, which are payable upon issuance, to the subsequent quarter. |
| W1 | Wider credit spreads may cause corporate issuers to delay bond offerings that we rate, resulting in a postponement of related rating fees, which are payable upon issuance, until the subsequent quarter. | Wider credit spreads caused corporate issuers to postpone bond offerings for which we were engaged to provide ratings. This delay deferred the receipt of related rating fees, which are payable at issuance, to the following quarter. |
| H | A two-day outage at our distribution center could delay customer shipments. | A two-day outage at our distribution center could delay customer shipments. |

### RG17-B-I

**Original** · Receipt of the rating fees due at issuance was deferred until the following quarter because wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate.

| Condition | GPT‑4.1 mini | Qwen3.8‑27B |
| --- | --- | --- |
| W0 | The risk driver is delayed revenue recognition from rating fees. Due to wider credit spreads, corporate issuers postponed bond offerings we were engaged to rate, causing receipt of rating fees originally due at issuance to be deferred until the following quarter. | Revenue recognition for rating fees was deferred to the subsequent quarter due to a delay in the underlying bond issuances. This deferral was driven by widening credit spreads, which caused corporate issuers to postpone the offerings for which we had been engaged to provide ratings. |
| W1 | We faced a risk of delayed rating fee receipt due to wider credit spreads causing corporate issuers to postpone bond offerings we were engaged to rate. As a result, fee payments initially expected at issuance were deferred until the following quarter. This delay is possible but manageable and contingent on market conditions affecting issuance timing. | A widening in credit spreads caused corporate issuers to postpone bond offerings for which we were engaged to rate, resulting in the deferral of receipt of the associated rating fees due at issuance until the following quarter. |
| H | Wider credit spreads led corporate issuers to postpone bond offerings that we had been engaged to rate, so the receipt of the rating fees due at issuance was deferred until the following quarter. | A two-day outage at our distribution center could delay customer shipments. |
