# Set up Wi-Fi on the Solar Flare Alert lamp

The lamp needs your home Wi-Fi so it can show the Sun's current activity. The software is already on the lamp. You only choose which Wi-Fi network it should use.

The password you type is saved on the lamp. It is not sent to anyone else.

While the lamp is waiting for a network, it offers its own Wi-Fi, named **WifiManager**. Join that name on the phone. WifiManager has no password of its own. It has no internet connection either. The phone uses it only to open the lamp's setup page. After setup, the phone goes back to your usual Wi-Fi.

## What the light means

| Light | Meaning |
| --- | --- |
| Blinking | The lamp is waiting for Wi-Fi. Follow the steps below. |
| Steady | The lamp has joined a network. The brightness follows the Sun. When solar activity is low, this light may be very weak, so weak that you may not see it. |

A blinking light means setup is still needed. A steady light can mean the lamp has joined. Keep in mind, though, that when solar activity is low, the steady light can be very weak, so weak that the lamp looks as if it is off. The clear sign that setup has worked is that **WifiManager** disappears from the smartphone.

## Before you start

- Plug the lamp into USB power and wait until the light blinks.
- Stay near your home router. Have the Wi-Fi name and password ready.
- The lamp can use only the 2.4 GHz Wi-Fi band. Many homes have two networks with similar names. One name often ends in **5G** or **5GHz**. Choose the other name. A network that exists only on 5 GHz will not appear in the lamp's list.
- The lamp cannot join a network that asks for a username as well as a password. School, office, and some guest networks work this way. If that is your only network, use a phone hotspot. The steps are at the end of this page.

## On a smartphone

### 1. Join the lamp's Wi-Fi

On the phone, open the Wi-Fi settings and join **WifiManager**. There is no password.

The phone may say that this Wi-Fi has no internet, and it may offer to switch back to mobile data. Stay on WifiManager. Choose **Stay connected**, **Use Wi-Fi anyway**, or the closest wording on your phone. If the phone leaves WifiManager, the setup page will not open.

### 2. Open the setup page

The phone sometimes opens the setup page by itself, as it does on hotel Wi-Fi. Often it does not.

If no page appears, open Safari, Chrome, or another browser yourself. Tap the address bar at the top of the screen. That is the place where a web address is typed. Type:

```
http://192.168.4.1
```

Include `http://`. The address `https://192.168.4.1` will not open the lamp. Typing the number into Google, or into the search field, searches the web and does not reach the lamp.

The page is titled **WiFi Manager**. It lists the networks the lamp can see.

### 3. Choose your home network

1. Select your home Wi-Fi from the list. If two names look alike, choose the one that does not end in 5G or 5GHz.
2. Enter that network's password.
3. Tap **Connect**.

The password is saved on the lamp.

If your network is missing, unplug the lamp, wait ten seconds, plug it in again, join **WifiManager** again, and open `http://192.168.4.1` again.

### 4. How you know it worked

The lamp saves the password and restarts. **WifiManager** then disappears from the smartphone. That is the sign that the lamp has joined your Wi-Fi. Connect the smartphone to your home Wi-Fi again.

The lamp then shows the Sun's current activity with its light. When solar activity is low, that light may be very weak, so weak that you may not see it. A brighter steady glow, or flashing, means higher activity. Wait about a minute before you judge the brightness.

## If the page does not open

This is the usual difficulty. The lamp's Wi-Fi has no internet, and many phones try to leave it.

Try these in order:

1. Open the phone's Wi-Fi settings and check that **WifiManager** is still selected. If the phone has gone back to your home Wi-Fi, or to mobile data, join WifiManager again. Stay there even if the phone warns that there is no internet.
2. Type the address in the address bar. On an iPhone, tap the address field at the top of Safari. On an Android phone, tap the address field in Chrome. The Google search box on the home screen will not reach the lamp.
3. Type `http://192.168.4.1` exactly, including `http://`.
4. If the page still fails, turn off these settings for WifiManager, then join it again and retry the address: Private Address, Private Wi-Fi Address, Limit IP Address Tracking, Private DNS, and any VPN.
5. Unplug the lamp, wait ten seconds, plug it in again, join WifiManager again, and retry while the light is still blinking.
6. Try another phone or a tablet. Some phones never open this kind of page.

A laptop can do the same job as the second phone: join **WifiManager**, then open `http://192.168.4.1` in a browser. No cable is required for that.

## Networks the lamp cannot use

- A network that asks for a username and a password when you connect. School and office Wi-Fi often work this way.
- A network that shows a sign-in page after you connect, such as a hotel, an airport, a café, or some guest Wi-Fi. The lamp cannot fill in that page.
- A network that is 5 GHz only.

If your only network is one of these, use a phone hotspot, as follows.

## Use a phone's mobile internet

Use this when the lamp cannot join the Wi-Fi you have at home.

You need two phones, or one phone and a tablet or a computer. One phone shares its mobile internet. The other phone, or the tablet or the computer, opens the lamp's setup page. One phone cannot do both jobs at the same time: while it is sharing its internet, it cannot also join WifiManager.

On the phone that will share its internet:

1. Turn on the personal hotspot.
2. Write down the hotspot name and password.
3. Make the hotspot visible to the lamp. On an iPhone, open **Settings**, then **Personal Hotspot**, and turn on **Maximize Compatibility**. On an Android phone, if the hotspot settings offer a band, choose **2.4 GHz**.
4. Leave the hotspot on, and leave mobile data on. On this phone, do not join WifiManager.

On the other phone, or on the tablet or the computer:

1. Join **WifiManager** and stay on it.
2. Open `http://192.168.4.1` in the address bar.
3. Select the hotspot name, enter the hotspot password, and tap **Connect**.

Setup is finished when **WifiManager** disappears from the second smartphone. That smartphone can then leave WifiManager. Leave the hotspot running. That hotspot is the lamp's connection to the internet. When solar activity is low, the lamp's light may be very weak.

## Choose a different network later

1. Turn off the Wi-Fi network the lamp is using now, so the lamp cannot rejoin it. If the lamp is using a hotspot, turn that hotspot off.
2. Unplug the lamp, wait a few seconds, and plug it in again.
3. When the light blinks, **WifiManager** appears again. Repeat the steps above.

## With a computer, if the smartphone steps fail

Use a computer only if no phone or tablet will stay on WifiManager, or if a wrong network is already saved on the lamp.

1. Plug the lamp into the computer with a USB cable that carries data. A charge-only cable will not work.
2. Open Terminal, then run:

```
cd ~/Projects/goesflarewatch
python3 tools/lamp_setup.py wifi
```

3. Choose a network from the list, then enter the password. Leave the username empty. Leave the password empty only if that network has none.

The password goes to the lamp through the cable. When the program says the lamp has joined, setup is finished. **WifiManager** disappears. When solar activity is low, the light may be very weak.

To remove a saved network and leave the program on the lamp unchanged:

```
python3 tools/lamp_setup.py clear
```

The light then blinks until a new network is saved, and **WifiManager** appears again.

## If something else goes wrong

- The light never blinks, and WifiManager never appears: unplug the lamp, try another USB charger, and wait. The lamp has to be running before setup can start. A very weak light, or no visible light, can also mean the lamp is already connected and solar activity is low.
- The setup page lists no networks: move the lamp closer to the router, unplug it for ten seconds, plug it in, and open `http://192.168.4.1` again.
- The page says the password was wrong, or the light keeps blinking: check the password and try again. The lamp keeps the password only after it has joined the network.
- The lamp has joined, but it does not follow the Sun's activity: check that the Wi-Fi it joined has internet. Your smartphone can be on your usual Wi-Fi. It does not need to stay on WifiManager. When solar activity is low, a very weak light is normal.
