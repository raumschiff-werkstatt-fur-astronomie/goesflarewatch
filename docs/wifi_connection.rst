Connecting to the WiFi
----------------------

The lamp needs your home Wi-Fi so it can show the Sun's current activity. The software is already on the lamp. You only choose which Wi-Fi network it should use.

The password you type is saved on the lamp. It is not sent to anyone else.

While the lamp is waiting for a network, it offers its own Wi-Fi, named **Solar Flare Alert**. Join that name on the smartphone. Solar Flare Alert has no password of its own. It has no internet connection either. The smartphone uses it only to open the lamp's setup page. After setup, the smartphone goes back to your usual Wi-Fi.

What the light means
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Light
     - Meaning
   * - Blinking
     - The lamp is waiting for Wi-Fi. Follow the steps below.
   * - Steady
     - The lamp has joined a network. The brightness follows the Sun. When solar activity is low, this light may be very weak, so weak that you may not see it.

A blinking light means setup is still needed. A steady light can mean the lamp has joined. Keep in mind, though, that when solar activity is low, the steady light can be very weak, so weak that the lamp looks as if it is off. The clear sign that setup has worked is that **Solar Flare Alert** disappears from the smartphone.

Before you start
~~~~~~~~~~~~~~~~

* Plug the lamp into USB power and wait until the light blinks.
* Stay near your home router. Have the Wi-Fi name and password ready.
* The lamp can use only the 2.4 GHz Wi-Fi band. Many homes have two networks with similar names. One name often ends in **5G** or **5GHz**. Choose the other name. A network that exists only on 5 GHz will not appear in the lamp's list.
* The lamp cannot join a network that asks for a username as well as a password. School, office, and some guest networks work this way. If that is your only network, use a smartphone hotspot. The steps are at the end of this page.

On a smartphone
~~~~~~~~~~~~~~~

1. Join the lamp's Wi-Fi
^^^^^^^^^^^^^^^^^^^^^^^^

On the smartphone, open the Wi-Fi settings and join **Solar Flare Alert**. There is no password.

The smartphone may say that this Wi-Fi has no internet, and it may offer to switch back to mobile data. Stay on Solar Flare Alert. Choose **Stay connected**, **Use Wi-Fi anyway**, or the closest wording on your smartphone. If the smartphone leaves Solar Flare Alert, the setup page will not open.

2. Open the setup page
^^^^^^^^^^^^^^^^^^^^^^

The smartphone sometimes opens the setup page by itself, as it does on hotel Wi-Fi. Often it does not.

If no page appears, open Safari, Chrome, or another browser yourself. Tap the address bar at the top of the screen. That is the place where a web address is typed. Type:

.. code-block:: text

   http://192.168.4.1

Include ``http://``. The address ``https://192.168.4.1`` will not open the lamp. Typing the number into Google, or into the search field, searches the web and does not reach the lamp.

The page is titled **Solar Flare Alert**. It lists the networks the lamp can see.

3. Choose your home network
^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. Select your home Wi-Fi from the list. If two names look alike, choose the one that does not end in 5G or 5GHz.
2. Enter that network's password.
3. Tap **Join this network**.

The password is saved on the lamp.

If your network is missing, unplug the lamp, wait ten seconds, plug it in again, join **Solar Flare Alert** again, and open ``http://192.168.4.1`` again.

4. How you know it worked
^^^^^^^^^^^^^^^^^^^^^^^^^

The lamp saves the password and restarts. **Solar Flare Alert** then disappears from the smartphone. That is the sign that the lamp has joined your Wi-Fi. Connect the smartphone to your home Wi-Fi again.

The lamp then shows the Sun's current activity with its light. When solar activity is low, that light may be very weak, so weak that you may not see it. A brighter steady glow, or flashing, means higher activity. Wait about a minute before you judge the brightness.

If the page does not open
~~~~~~~~~~~~~~~~~~~~~~~~~

This is the usual difficulty. The lamp's Wi-Fi has no internet, and many smartphones try to leave it.

Try these in order:

1. Open the smartphone's Wi-Fi settings and check that **Solar Flare Alert** is still selected. If the smartphone has gone back to your home Wi-Fi, or to mobile data, join Solar Flare Alert again. Stay there even if the smartphone warns that there is no internet.
2. Type the address in the address bar. On an iPhone, tap the address field at the top of Safari. On an Android smartphone, tap the address field in Chrome. The Google search box on the home screen will not reach the lamp.
3. Type ``http://192.168.4.1`` exactly, including ``http://``.
4. If the page still fails, turn off these settings for Solar Flare Alert, then join it again and retry the address: Private Address, Private Wi-Fi Address, Limit IP Address Tracking, Private DNS, and any VPN.
5. Unplug the lamp, wait ten seconds, plug it in again, join Solar Flare Alert again, and retry while the light is still blinking.
6. Try another smartphone or a tablet. Some smartphones never open this kind of page.

A laptop can do the same job as the second smartphone: join **Solar Flare Alert**, then open ``http://192.168.4.1`` in a browser. No cable is required for that.

Networks the lamp cannot use
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* A network that asks for a username and a password when you connect. School and office Wi-Fi often work this way.
* A network that shows a sign-in page after you connect, such as a hotel, an airport, a café, or some guest Wi-Fi. The lamp cannot fill in that page.
* A network that is 5 GHz only.

If your only network is one of these, use a smartphone hotspot, as follows.

Use a smartphone's mobile internet
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use this when the lamp cannot join the Wi-Fi you have at home.

You need two smartphones, or one smartphone and a tablet or a computer. One smartphone shares its mobile internet. The other smartphone, or the tablet or the computer, opens the lamp's setup page. One smartphone cannot do both jobs at the same time: while it is sharing its internet, it cannot also join Solar Flare Alert.

On the smartphone that will share its internet:

1. Turn on the personal hotspot.
2. Write down the hotspot name and password.
3. Make the hotspot visible to the lamp. On an iPhone, open **Settings**, then **Personal Hotspot**, and turn on **Maximize Compatibility**. On an Android smartphone, if the hotspot settings offer a band, choose **2.4 GHz**.
4. Leave the hotspot on, and leave mobile data on. On this smartphone, do not join Solar Flare Alert.

On the other smartphone, or on the tablet or the computer:

1. Join **Solar Flare Alert** and stay on it.
2. Open ``http://192.168.4.1`` in the address bar.
3. Select the hotspot name, enter the hotspot password, and tap **Connect**.

Setup is finished when **Solar Flare Alert** disappears from the second smartphone. That smartphone can then leave Solar Flare Alert. Leave the hotspot running. That hotspot is the lamp's connection to the internet. When solar activity is low, the lamp's light may be very weak.

Choose a different network later
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Turn off the Wi-Fi network the lamp is using now, so the lamp cannot rejoin it. If the lamp is using a hotspot, turn that hotspot off.
2. Unplug the lamp, wait a few seconds, and plug it in again.
3. When the light blinks, **Solar Flare Alert** appears again. Repeat the steps above.

If something else goes wrong
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* The light never blinks, and Solar Flare Alert never appears: unplug the lamp, try another USB charger, and wait. The lamp has to be running before setup can start. A very weak light, or no visible light, can also mean the lamp is already connected and solar activity is low.
* The setup page lists no networks: move the lamp closer to the router, unplug it for ten seconds, plug it in, and open ``http://192.168.4.1`` again.
* The page says the password was wrong, or the light keeps blinking: check the password and try again. The lamp keeps the password only after it has joined the network.
* The lamp has joined, but it does not follow the Sun's activity: check that the Wi-Fi it joined has internet. Your smartphone can be on your usual Wi-Fi. It does not need to stay on Solar Flare Alert. When solar activity is low, a very weak light is normal.
