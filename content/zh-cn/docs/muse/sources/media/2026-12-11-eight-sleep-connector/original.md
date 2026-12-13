来源：https://www.allthingsmuse.com/articles/eight-sleep-muse-connector
取文：2026-12-12，直接下载后用 extract.py 抽取

Eight Sleep's Muse connector lets Muse cool your Pod, manage alarms, and answer questions about your sleep scores, stages, and heart metrics.

![Eight Sleep Muse connector: control Pod cooling and temperature, set alarms, and check sleep scores, stages, and heart metrics through Meta's AI agent.](images/img-01-6b334c.webp)

Muse can now cool your bed before you get into it. [Eight Sleep announced the connector on X](https://x.com/eightsleep) on December 9, saying that in Muse you can “cool your Pod, set alarms, or ask how you slept,” and that connecting an account starts by asking Muse. [AgentReady’s connector tracker](https://agentready.co/new/muse/2026-12-10) dates the connector’s launch in Muse to December 10.

The connector both reads sleep data and makes changes, with the user’s approval for each change. Users can see sleep scores, stages, and heart metrics, check the Pod’s status and temperature settings, and manage alarms and their own side of the Pod. They can also ask Muse to [move their bedtime or tell them about their sleep](https://sleeplab-guide.pages.dev/news).

## A Closed Device, Opened to an Agent

Eight Sleep’s Pods have not been easy to automate from the outside. The connector gives Muse direct control over Pod temperatures and bedtimes, and lets it answer sleep questions, on hardware that [RuntimeWire notes lacks a public API or Matter support](https://runtimewire.com/article/eight-sleep-gives-meta-s-muse-ai-agent-direct-control-over-pod-temperatures-and). That makes the connector the sanctioned route in.

Muse already controls other parts of a home. [Tuya’s open-source skill lets Muse control smart home devices](https://www.allthingsmuse.com/articles/tuya-cloud-devices-muse-smart-home/) such as lights, outlets, air conditioners, cameras, and sensors through Tuya’s cloud. Eight Sleep adds the bed itself, and with it a kind of personal data most smart home devices do not hold, including how long you slept, in which stages, and what your heart did overnight.

## Muse Is Not First Here

Eight Sleep had already shipped a ChatGPT plugin and a Grok Bot connector before this launch, and AgentReady lists the connector as available in ChatGPT, Cursor, and Grok Bot as well as Muse.

Other connector launches this month followed a similar pattern. [DoorDash became a Muse connector](https://www.allthingsmuse.com/articles/doordash-muse-connector/) on December 8 and [Grubhub followed](https://www.allthingsmuse.com/articles/grubhub-muse-connector/) a day later, both services users could already reach through other assistants, and Meta added [seven business connectors, including Adobe, HubSpot, and Xero](https://www.allthingsmuse.com/articles/muse-small-business-connectors-meta-one/), on December 10. The directory Meta opened to developers in September, which [drew 1,500 developer applications in its first week](https://www.allthingsmuse.com/articles/muse-connector-platform/), continues to fill with services people already have accounts with.

Eight Sleep’s current Pod 6 is its sixth generation, sold in 37 countries. Separately, an Eight Sleep engineer replied to users this week that iOS Shortcuts support is coming in the next app release and an Apple Watch app shortly after, with no dates attached, according to SleepLab. Muse users can use the connector now by asking Muse to connect Eight Sleep and approving the account link, which puts the Pod’s temperature, alarms, and sleep data in the conversation.
