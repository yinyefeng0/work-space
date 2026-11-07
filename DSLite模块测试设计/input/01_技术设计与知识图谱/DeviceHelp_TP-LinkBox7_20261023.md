# TP-LinkBox 7 设备 Help

机型：TP-LinkBox 7
硬件：TP-LinkBox 7 v1.0 00000000
固件：235.0.4_Beta
采集时间：2026-10-23T01:48:58.944230+00:00
管理地址：https://192.168.1.1/
模块数：151
原始 Help 文件：DeviceModules_20261023_094849_eafb94_help_1.js

## DU · Deployment Unit

Help key: DU

On this page, you can install the applications.

type: paragraph

#### To install an application:

1. Click Add.

2. Enter an URL that links to the application.

3. Enter the container’s UUID (Universally Unique Identifier).

4. If the URL requires a username and password to download applications, you need to enter them. If the URL doesn’t require a username or password, leave them blank.

5. Click OK to save.

type: step

## EU · Execution Unit

Help key: EU

This page allows you to start or stop the applications.

type: paragraph

## PINManagement · PIN Management

Help key: PINManagement

You can configure your PIN code on this page.

type: paragraph

#### SIM Card Status

Shows the status of your SIM card.

type: name

#### PIN Lock

You can select whether to enable this function or not. Once the PIN Lock function is enabled, every time you start the device with this SIM card inserted, you need to enter the PIN code. But you can go to enable the Auto-unlock PIN function, which could save you this trouble.

type: name

#### Auto-unlock PIN

When the PIN code is required upon device restarting, it will be validated automatically once. If validation failed, you need to enter the PIN code on the PIN Management page.

type: name

#### PIN

Personal Identification Number of the SIM card. It consists of 4-8 digits.

type: name

#### PUK

PIN Unlocked Key. It consists of 8 digits.

type: name

#### Remaining Attempts

Shows how many attempts are left for you to try entering the PIN or PUK code. You have 3 attempts at most for entering the PIN code and 10 attempts at most for entering the PUK code.

type: name

## accessControl · Access Control

Help key: accessControl

Access Control is used to allow or block specific client devices from accessing the network. When a device is blocked, it is unable to communicate with other devices or connect to the Internet.

section: s_access_control

type: paragraph

#### To control access

1. Toggle On to enable Access Control.

A. If you want to block access from the devices in the list below, select Deny List.

section: s_access_control

type: paragraph

B. If you want to allow access only from the devices in the list below, select Allow List.

section: s_access_control

type: paragraph

Select an access mode according to the needs and click Save.

section: s_access_control

type: paragraph

3. In Devices in Deny List/Allow List section, click Add. Enter the Device Name and MAC Address of the device. Click Save.

section: s_access_control

type: step

Note If you want to disable this entry, click the Bulb icon.

section: s_access_control

type: paragraph

Online Devices

section: s_online_device

type: title

This table displays the information of all connected devices.

section: s_online_device

type: paragraph

## advanceLte · Mobile WAN

Help key: advanceLte

#### Mobile Data

It is enabled by default. You can disable it to prohibit Internet access.

type: name

#### Data Roaming

It is disabled by default. If disabled, data service is not allowed when roaming. If enabled, data service is allowed when roaming, but may incur significant roaming charges.

type: name

#### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

#### Network Mode

The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.

type: name

#### Profile Name

The name of the profile you've selected.

type: name

#### PDP Type

Select the type of your PDP (Packet Data Protocol).

type: name

#### APN

Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.

type: name

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.

type: name

#### Authentication Type

##### NONE

No any authentication is needed.

type: name

##### PAP

Password Authentication Protocol. This protocol allows the device to establish authentication with the peer using two handshakes. Select this option if the ISP requires this authentication type.

type: name

##### CHAP

Challenge Handshake Authentication Protocol. This protocol allows the device to establish authentication with the peer using three handshakes and checking the peer identity periodically. Select this option if the ISP requires this authentication type.

type: name

Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.

type: name

#### Create Profile

Create a new dial-up profile. Up to 8 profiles can be added.

type: name

#### External Antennas

External antenna is off by default. After enabling, the external antenna will replace the built-in antenna. Please confirm that you have installed two external antennas, otherwise the mobile network of the device will not work normally. And please disable this function when the external antenna is not installed.

display: INCLUDE_LTE_ANTENNA_TYPE == 1

type: name

## alg · ALG

Help key: alg

ALG (Application Layer Gateway) allows customized NAT (Network Address Translation) traversal filters to be plugged into the gateway to support address and port translation for certain application layer "control/data" protocols FTP, TFTP, H323 etc. Enabling ALG is recommended.

type: paragraph

#### PPTP Pass-through

If enabled, it allows Point-to-Point sessions to be tunneled through an IP network and passed through the router.

type: name

#### L2TP Pass-through

If enabled, it allows Layer 2 Point-to-Point sessions to be tunneled through an IP network and passed through the router.

type: name

#### IPSec Pass-through

If enabled, it allows IPSec (Internet Protocol Security) to be tunneled through an IP network and passed through the router. IPSec uses cryptographic security services to ensure private and secure communications over IP networks.

type: name

#### FTP ALG

If enabled, it allows FTP (File Transfer Protocol) clients and servers to transfer data via NAT.

type: name

#### TFTP ALG

If enabled, it allows TFTP (Trivial File Transfer Protocol) clients and servers to transfer data via NAT.

type: name

#### H323 ALG

If enabled, it allows Microsoft NetMeeting clients to communicate via NAT.

type: name

#### RTSP ALG

If enabled, it allows media player clients to communicate with streaming media servers via NAT.

type: name

#### SIP ALG

If enabled, it allows clients communicate with SIP (Session Initiation Protocol) servers via NAT.

type: name

## applicationList · Application List

Help key: applicationList

On this page, you can view the Application List. The Application List shows information about PID, Command, State, CPU Time, Priority, and Memory. You can filter the applications by their state. When the application state is Running, the state value is in green. When the application state is Dead or Zombie, the state value is in red.

type: paragraph

## arpBind · IP & MAC Binding

Help key: arpBind

IP & MAC Binding (also known as ARP Binding) is useful for controlling access of a specific device in the LAN by binding the IP address and the MAC address of the device together. IP & MAC binding also prevents other devices from using a specific IP address.

section: s_ip_mac_binding

type: paragraph

#### To set up a device with IP & MAC Binding

1. Click Add.

2. Enter the MAC Address of the device.

3. Enter an IP Address that you want to bind to the above MAC address.

4. Select Enable This Entry.

5. Click Save.

section: s_ip_mac_binding

type: step

Note<br>1. You cannot bind the same IP address to more than one MAC address.<br>2. If you want to disable this entry, click the Bulb icon.

section: s_ip_mac_binding

type: paragraph

ARP List

section: s_arp_list

type: title

This table displays the MAC address and IP address of the currently connected device(s).

section: s_arp_list

type: paragraph

## authThirdParty · Authorize Third-Party Services

Help key: authThirdParty

Once enabled, we will share your clients' information with third-party services to identify your clients better. We won't save your private information.

type: paragraph

## backNRestore · Backup & Restore

Help key: backNRestore

The Backup & Restore feature allows you to back up the router's current configuration for recovery, or simply restore the router to default settings.

type: paragraph

<strong>Note</strong><br>Please do NOT power off the router during the backup or restore process.

type: paragraph

Backup

section: s_backup

type: title

It's highly recommended to back up the current configuration, in case a recovery is needed to restore the router to its previous state.

section: s_backup

type: paragraph

#### To backup current configuration

1. Click Backup.

2. Wait for the router to back up the current configuration.

section: s_backup

type: step

Restore

section: s_restore

type: title

You can restore the router to a previous status from a backup file.

section: s_restore

type: paragraph

#### To restore from a backup

1. Click Browse.

2. Locate and select the backup file.

3. Click Restore.

section: s_restore

type: step

Factory Default Restore

section: s_factory_default_restore

type: title

Factory Default Restore will erase the router’s settings.

section: s_factory_default_restore

type: paragraph

#### <b>To restore settings to their default values (except login and cloud account information)</b>

1. Click <b>Restore</b>. Then confirm the action when prompted.

2. Wait until the router is reset and reboots, then use your current login or cloud account to log in

section: s_factory_default_restore

type: step

#### <b>To restore all settings to their factory default values</b>

1. Click <b>Factory Restore</b>. Then confirm the action when prompted.

2. Wait until the router is reset and reboots, then create a password to log in.

section: s_factory_default_restore

type: step

## basic3g · Mobile USB-Dongle Settings

Help key: basic3g

#### Enable the Wireless USB-Dongle as a backup solution for Internet access

Select the checkbox to enable 3G/4G as a backup solution for Internet access.

type: name

#### Wireless USB-Dongle Status

Displays whether or not a USB 3G/4G modem is plugged into the router.

type: name

#### SIM PIN Status

Displays the PIN status of the SIM card, including Failed to Connect Script, Ready, PIN Locked, PUK Locked, or Unknown Error.

type: name

#### Mobile ISP

Displays the ISP (Internet Service Provider) of the 3G or 4G network. You can select your mobile ISP after you enable 3G/4G as a backup solution for Internet access.

type: name

#### Connection Status

Displays whether or not the router is connected to the 3G or 4G network.

type: name

## cloudBasic · TP-Link Cloud

Help key: cloudBasic

TP-Link Cloud service lets you remotely monitor your network in real-time,access and manage your TP-Link devices from the Internet at anytime and anywhere.

type: paragraph

Account Information

display: $.helpControl.cloudLogin

type: title

Displays your TP-Link Cloud account information. You can edit the account information by clicking the Edit icon.

display: $.helpControl.cloudLogin

type: paragraph

Device Information

display: $.helpControl.cloudLogin

type: title

Displays your device information, including the cloud account that is managing the device.

display: $.helpControl.cloudLogin

type: paragraph

Bound Accounts

display: $.helpControl.cloudLogin&&$.helpControl.cloudRole==0

type: title

You can bind more than one TP-Link account with this router to let more family members to manage your home network. This table displays all the cloud accounts that are currently bound to it.

display: $.helpControl.cloudLogin&&$.helpControl.cloudRole==0

type: paragraph

#### To bind a new user account with this router

1. Click Bind.

2. Enter the registered email that you want to bind.

3. Click Save.

display: $.helpControl.cloudLogin&&$.helpControl.cloudRole==0

type: step

## cwmp · CWMP Settings

Help key: cwmp

CWMP (CPE WAN Management Protocol, also called TR-069) allows Auto-Configuration Server (ACS) to perform auto-configuration, provision, connection, and diagnostics to this device. You may configure this function under your ISP's instructions.

type: paragraph

#### CWMP

Toggle On to enable the CWMP (CPE WAN Management Protocol) feature.

type: name

#### Inform

Enable this feature to send an Inform message to the ACS (Auto Configuration Server) periodically.

type: name

#### Inform Interval

Enter the time in seconds when the Inform message will be sent to the ACS.

type: name

#### ACS URL

Enter the web address of the ACS which is provided by your ISP.

type: name

#### ACS Username/Password

Enter the username and password to log in to the ACS server.

type: name

#### Interface used by TR-069 client

Select which interface to be used by the TR-069 client.

type: name

#### Display SOAP messages on serial console

Toggle to enable or disable this feature.

type: name

#### Connection Request Authentication

##### Username/Password

Enter the username and password for the ACS server to log in the router.

type: name

##### Path

Click Manual and enter a path, or click Random to generate a random path.

type: name

##### Port/URL

Enter the port and URL that connects to the ACS server.

type: name

Select this checkbox to enable authentication for the connection request.

type: name

#### Simple Traversal of UDP over NATs

##### STUN Maximum Keep Alive Period

Enter the maximum keep alive time period.

type: name

##### STUN Minimum Keep Alive Period

Enter the minimum keep alive time period.

type: name

##### STUN Server Address

Enter the STUN server address.

type: name

##### STUN Server Port

Enter the STUN server port.

type: name

##### STUN Server Username

Enter the STUN server username.

type: name

##### STUN Server Password

Enter the STUN server password.

type: name

Select this checkbox to enable STUN for the connection request.

type: name

#### Get RPC methods

Click to get the methods to support CWMP.

display: 0

type: name

#### CWMP ACL

##### Remote

Allow every IP address or a specific IP address from Remote ACS (from WAN interface) to connect CPE.

display: INCLUDE_CWMP_CONNECTION_ACL

type: name

##### Local

Allow any Local ACS (from LAN interface) to connect CPE.

display: INCLUDE_CWMP_CONNECTION_ACL

type: name

Configure CWMP ACL (Access Control List).

display: INCLUDE_CWMP_CONNECTION_ACL

type: name

#### Certificate

##### CA certificate

Toggle On to enable the server verification of CA certificate.

display: INCLUDE_CWMP_SSL_VERIFY_PEER

type: name

##### Custom Certificate

Toggle On to enable the server verification with a custom CA certificate.

display: INCLUDE_CWMP_SSL_CERT_SETTING

type: name

##### Upload CA cerfificate

Upload a custom CA cerfificate File.

display: INCLUDE_CWMP_SSL_CERT_SETTING

type: name

Configure CWMP CA Certificate.

display: INCLUDE_CWMP_SSL_VERIFY_PEER

type: name

## dataSettings · Data Settings

Help key: dataSettings

On this page you can view the data statistics and set a data limit to better control your data usage so that you will not exceed the data package provided by your carrier.

type: paragraph

You can view the total data used. If you want to view the monthly data used, you can toggle on <b>Monthly Data Statistics</b>.  Note that you'd better send messages to your carrier for the most accurate data usage statistics.

type: paragraph

#### To set a data limit

1. Toggle on <b>Data Limit</b>.

2. Enter the total allowance provided by your carrier. When your data usage reaches the allowance, the device will automatically disconnect from the internet.

3. Enter the usage alert percentage. When your data usage reaches this proportion of the total allowance, you will receive a message.

4. Enter the phone number via which you will receive the alert message. You will also receive a message if the device automatically disconnects from the internet when your data usage reaches the allowance.

5. Toggle on <b>Monthly Data Statistics</b> and enter the start date if you want to view the monthly data used and set a monthly data limit.

6. Click <b>Save</b>.

type: step

## ddns · Dynamic DNS Settings

Help key: ddns

DDNS (Dynamic Domain Name System) allows you to assign a fixed host and domain name to a dynamic Internet IP address. It is useful when you are hosting your own website, FTP server, or another server behind the router. To begin, you need to sign up with a Dynamic DNS service provider such as <a href='http//www.dyndns.com'>www.dyndns.com</a>.

type: paragraph

#### To set up a Dynamic DNS

1. Select a Dynamic DNS service provider: TP-Link,Dyndns,or NO-IP. It is recommended that you select TP-Link so you can enjoy TP-Link’s superior DDNS service.

2. If you select TP-Link DDNS,click <b>Log in</b> and log in with your TP-Link ID.If you select Dyndns or NO-IP,continue with the steps below:

3. Enter the username and password of the Dynamic DNS account. If you don’t have a DDNS account, click <b>Go to Register</b> to register first.

4. Enter the domain name you received from the Dynamic DNS service provider.

5. Click Log in and click Save.

display: ($.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1) && INCLUDE_DDNS_IPV6 === 0

type: step

#### To set up a Dynamic DNS

1. Select a Dynamic DNS service provider: TP-Link,Dyndns,or NO-IP. It is recommended that you select TP-Link so you can enjoy TP-Link’s superior DDNS service.

2. If you select TP-Link DDNS,click <b>Log in</b> and log in with your TP-Link ID.If you select Dyndns or NO-IP,continue with the steps below:

3. Enter the username and password of the Dynamic DNS account. If you don’t have a DDNS account, click <b>Go to Register</b> to register first.

4. Enter the domain name you received from the Dynamic DNS service provider.

5. If you need to update the ipv6 address of the domain name under dual-stack dial-up or dslite dial-up, please enable Via IPv6

6. Click Log in and click Save.

display: ($.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1) && INCLUDE_DDNS_IPV6 === 1

type: step

#### Note

If you want to use a new DDNS account, please log out first, and then log in with the new account.

display: $.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1

type: paragraph

Domain Name List

display: $.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1

type: title

This table displays the Dynamic DNS domain names that are registered to your TP-Link Cloud account.

display: $.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1

type: paragraph

#### To register a new domain name

1. Click Register.

2. Enter the domain name.

3. Click Save.

display: $.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1

type: step

## ddos · DoS Protection

Help key: ddos

SPI (Stateful Packet Inspection) Firewall prevents cyber attacks and validates the traffic that is passing through the router based on the protocol. By default, this feature is enabled.

display: INCLUDE_FIREWALL_LEVEL == 0 && INCLUDE_ADVANCED_FIREWALL == 0

section: s_spi_firewall

type: paragraph

##### High

High-level firewall allows outgoing HTTP, HTTPS, SMTP, POP3, IMAP, and SSH service connections, and silently drops unknown incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0

section: s_firewall_level

type: name

##### Medium

Medium-level firewall allows all outgoing connections, and silently drops unknown incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0

section: s_firewall_level

type: name

##### Low

Low-level firewall allows all outgoing connections and incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0

section: s_firewall_level

type: name



display: INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0

section: s_spi_firewall

type: paragraph

DoS Protection

display: INCLUDE_ADVANCED_FIREWALL == 0

section: s_dos_protection

type: title

DoS (Denial of Service) Protection protects the LAN against DoS attacks from flooding the network with server requests. You can filter the following three kinds of attacks according to the needs. There are four levels for each filtering

section: s_dos_protection

type: paragraph

##### Off

No protection.

section: s_dos_protection

type: name

##### Low

Low-level of protection and low impact on router performance.

section: s_dos_protection

type: name

##### Middle

Moderate-level of protection and semi-noticeable impact on router performance.

section: s_dos_protection

type: name

##### High

High-level of protection but a noticeable impact on router performance.

section: s_dos_protection

type: name



section: s_dos_protection

type: paragraph

#### ICMP-Flood Attack Filtering

Enable to prevent the ICMP (Internet Control Message Protocol) flood attack.

section: s_dos_protection

type: name

#### UDP-Flood Attack Filtering

Enable to prevent the UDP (User Datagram Protocol) flood attack.

section: s_dos_protection

type: name

#### TCP-Flood Attack Filtering

Enable to prevent the TCP-SYN (Transmission Control Protocol-Synchronize) flood attack.

section: s_dos_protection

type: name

Blocked DoS Host List

section: s_blocked_dos_host_list

type: title

This table displays the IP address and MAC address of the blocked DoS host(s).

section: s_blocked_dos_host_list

type: paragraph

DoS Protection Level Settings

section: s_dos_protection_level_settings

type: title

The DoS Protection protects the router from ICMP-Flood, UDP-Flood, and TCP-SYN-Flood attacks. Here you can specify the thresholds to trigger the corresponding protection.

section: s_dos_protection_level_settings

type: paragraph

#### ICMP-Flood Protection Level

Enter a value between 5 and 3600 to trigger the ICMP-Flood protection immediately when the number of ICMP packets exceeds the preset threshold value.

section: s_dos_protection_level_settings

type: name

#### UDP-Flood Protection Level

Enter a value between 5 and 3600 to trigger the UDP-Flood protection immediately when the number of UDP packets exceeds the preset threshold value.

section: s_dos_protection_level_settings

type: name

#### TCP-SYN-Flood Protection Level

Enter a value between 5 and 3600 to trigger the TCP-SYN-Flood protection immediately when the number of TCP-SYN packets exceeds the preset threshold value.

section: s_dos_protection_level_settings

type: name

## deviceIsolation · Device Isolation

Help key: deviceIsolation

While isolated, isolate devices (these devices) can still access the Internet and communicate with other isolated devices. However, isolated devices (these devices) cannot transfer data with devices on your home, including managing gateway devices accessing USB devices, etc.

type: paragraph

## dhcp · DHCP Server

Help key: dhcp

The DHCP (Dynamic Host Configuration Protocol) server is enabled by default and dynamically assigns TCP/IP parameters to client devices from the IP Address Pool. DO NOT disable DHCP unless you have another DHCP server, or you want to manually assign the TCP/IP parameters to every client device on the network.

section: s_dhcp_server

type: paragraph

#### IP Version

Select the IP version to modify the corresponding settings.

section: s_dhcp_server

type: name

IPv4

section: s_dhcp_server

type: title2

#### MAC Address

The unique physical address assigned to the Ethernet (LAN) port of the router.

section: s_dhcp_server

type: name

#### IP Address

Displays the router's default IP address which is used to log in to the router's web management page. You can change it to another one.

section: s_dhcp_server

type: name

#### Subnet Mask

Select an assigned identifier used by the LAN port to route Internal and External traffic or enter a new subnet mask.

section: s_dhcp_server

type: name

#### Note

If the new LAN IP address is not in the same subnet with the old one, the IP Address Pool in the DHCP server will be automatically configured; however, the Virtual Server and DMZ Host will not take effect until they are reconfigured.

section: s_dhcp_server

type: paragraph

#### IGMP Snooping

The IGMP (Internet Group Management Protocol) Snooping feature allows the router to only forward multicast traffic to ports that have requested them.

section: s_dhcp_server

type: name

#### Second IP

Select the checkbox to enable Second IP and enter the secondary IP address and subnet mask to be used to access the web-based management page .

section: s_dhcp_server

type: name

#### DHCP Server

##### IP Address Pool

Enter the range of IP addresses that can be leased to the clients.

section: s_dhcp_server

type: name

##### Address Lease Time

Enter the time duration (between 1 and 2880 minutes) in which an IP address is leased to a client. The default value is 120.

section: s_dhcp_server

type: name

##### Default Gateway

Keep the default gateway address, or specify a default gateway if your network has multiple gateways. This field is optional.

section: s_dhcp_server

type: name

##### Default Domain

Enter the DHCP domain name if your internet service provider has provided one. This field is optional.

section: s_dhcp_server

type: name

##### Primary DNS

Keep the default primary DNS server address, or enter the one provided by your service provider. This field is optional.

section: s_dhcp_server

type: name

##### Secondary DNS

Enter the secondary DNS address if your internet service provider has provided one. This field is optional.

section: s_dhcp_server

type: name

Select this option if you want the router to provide the TCP/IP configuration for all the PC(s) that are connected to it on the LAN.

section: s_dhcp_server

type: name

#### DHCP Relay

##### Remote Server Address

The IP address of the remote DHCP server that runs on the WAN side.

section: s_dhcp_server

type: name

Select this option if you want this group to function as a DHCP relay agent that forwards the DHCP requests from local PCs to the remote DHCP server that runs on the WAN side.

section: s_dhcp_server

type: name

IPv6

section: s_dhcp_server

type: title2

#### Group

Displays the group name of the current DHCP server.

section: s_dhcp_server

type: name

#### Address Type

Select a type to assign IPv6 addresses to the computers in your LAN.

section: s_dhcp_server

type: name

#### RADVD

##### Enable RDNSS

Select the checkbox to enable the RDNSS feature.

section: s_dhcp_server

type: name

##### Enable ULA Prefix

###### ULA Prefix

Enter the ULA Prefix.

section: s_dhcp_server

type: name

###### ULA Prefix Length

Enter the ULA Prefix Length. The default is 64.

section: s_dhcp_server

type: name

Select the checkbox to enable the ULA Prefix feature.

section: s_dhcp_server

type: name

Select this option to assign IPv6 addresses to the computers in your LAN via RADVD.

section: s_dhcp_server

type: name

#### DHCPv6 Server

##### Starting/Ending IPv6 Address

Enter the starting/ending IPv6 address provided by the ISP.

section: s_dhcp_server

type: name

##### Address Lease Time

Enter the time duration in which an IPv6 address is leased to a client. The default value is 7200.

section: s_dhcp_server

type: name

Select this option to assign IPv6 addresses to the computers in your LAN via DHCPv6 Server.

section: s_dhcp_server

type: name

#### Site Prefix Type

##### Delegated

Select a WAN connection from the drop-down list to delegate the prefix by the DHCPv6 server from the ISP.

section: s_dhcp_server

type: name

##### Static

Enter a static IPv6 prefix and IPv6 site prefix length. The default length is 64.

section: s_dhcp_server

type: name

Select Delegated to get a prefix delegation from a WAN connection, or Static to designate an address prefix manually. Clients in LAN will generate an IPv6 address with this prefix.

section: s_dhcp_server

type: name

Client List

section: s_client_list

type: title

Displays the information of currently connected devices.

section: s_client_list

type: paragraph

Address Reservation

section: s_address_reservation

type: title

Displays the corresponding parameters of IP-reserved devices.

section: s_address_reservation

type: paragraph

#### To reserve an IP address for an DHCP client

1. Click <b>Add</b>.

2. Click <b>Scan</b> to choose a currently connected device from the DHCP Client List; or enter the MAC address of your desired client in the MAC Address field and the IP address that you want to reserve for the client in the IP Address field.

3. Select the group that the client belongs to.

4. Select <b>Enable This Entry</b>.

5. Click <b>Save</b>.

section: s_address_reservation

type: step

If you want to disable this entry, click the Bulb icon.

section: s_address_reservation

type: paragraph

Condition Pool

section: s_condition_pool

type: title

Condition Pool is used to configure IP address pools for certain devices or is used under the guidance of your device provider. The table displays the corresponding parameters of all the condition pools.

section: s_condition_pool

type: paragraph

#### To add a condition pool

1. Click <b>Add</b>.

2. Give a description to the condition pool in the Device Name field.

3. Enter a value to identify the vendor and functionality of the DHCP client.

4. Enter the starting/ending IP address to decide the IP address range the DHCP server can assign to clients.

5. Enter the default gateway of the DHCP server.

6. Select a device type from the drop-down list to decide which kind of device will obtain IP address from this pool.

7. Select an option from the drop-down list and enter the option value.

8. The Option is mainly used to verify whether the IP originates from a legitimate DHCP server. This is determined by checking whether the DHCP message contains the configured option value and whether it is correct, thereby deciding whether to use the IP assigned by that DHCP message.

9. Select a group from the drop-down list.

10. Select <b>Enable This Entry</b>.

11. Click <b>Save</b>.

section: s_condition_pool

type: step

If you want to disable this entry, click the Bulb icon.

section: s_condition_pool

type: paragraph

Flow Control

display: INCLUDE_FLOW_CONTROL

type: title

With this option enabled, when a device gets overloaded it will send a PAUSE frame to notify the peer device to stop sending data for a specified period of time, thus avoiding the packet loss caused by congestion.

display: INCLUDE_FLOW_CONTROL

type: paragraph

## dhcpAP · DHCP Server

Help key: dhcpAP

DHCP (Dynamic Host Configuration Protocol) server dynamically assigns TCP/IP configuration to the client devices from an IP address pool. DO NOT disable the default DHCP server unless you have another DHCP server or you wish to manually assign the TCP/IP configuration to individual clients on your network.

type: paragraph

#### IP Address Pool

Enter the range of IP addresses that can be leased to the clients.

type: name

#### Address Lease Time

Enter the time duration that an IP address is leased to the client between 1 and 2880 minutes.

type: name

#### Default Gateway

Enter the LAN IP address. (Optional)

type: name

#### DNS Server/Secondary DNS Server

Enter the DNS server addresses as provided by your ISP. (Optional)

type: name

Client List

section: s_client_list

type: title

#### Total Clients

Displays the total number of the associated DHCP clients.

section: s_client_list

type: name

#### Client Name

Displays the name of the DHCP client.

section: s_client_list

type: name

#### MAC Address

Displays the MAC address.

section: s_client_list

type: name

#### Assigned IP Address

Displays the allocated IP address to the client by the DHCP server.

section: s_client_list

type: name

#### Leased Time

Displays the time duration of the IP address that has been leased to the client.

section: s_client_list

type: name

#### Refresh

Click to update the DHCP Client List.

section: s_client_list

type: name

## dhcpBasic · LAN IP

Help key: dhcpBasic

The DHCP (Dynamic Host Configuration Protocol) server is enabled by default and dynamically assigns TCP/IP parameters to client devices from the IP Address Pool. DO NOT disable DHCP unless you have another DHCP server, or you want to manually assign the TCP/IP parameters to every client device on the network.

section: s_dhcp_server

type: paragraph

#### IP Version

Select the IP version to modify the corresponding settings.

section: s_dhcp_server

type: name

IPv4

section: s_dhcp_server

type: title2

#### MAC Address

The unique physical address assigned to the Ethernet (LAN) port of the router.

section: s_dhcp_server

type: name

#### IP Address

Displays the router's default IP address which is used to log in to the router's web management page. You can change it to another one.

section: s_dhcp_server

type: name

#### Subnet Mask

Select an assigned identifier used by the LAN port to route Internal and External traffic or enter a new subnet mask.

section: s_dhcp_server

type: name

#### Note

If the new LAN IP address is not in the same subnet with the old one, the IP Address Pool in the DHCP server will be automatically configured; however, the Virtual Server and DMZ Host will not take effect until they are reconfigured.

section: s_dhcp_server

type: paragraph

#### IP Address Pool

Enter the range of IP addresses that can be leased to the clients.

section: s_dhcp_server

type: name

IPv6

section: s_dhcp_server

type: title2

#### Group

Displays the group name of the current DHCP server.

section: s_dhcp_server

type: name

#### Address Type

Select a type to assign IPv6 addresses to the computers in your LAN.

section: s_dhcp_server

type: name

#### RADVD

##### Enable RDNSS

Select the checkbox to enable the RDNSS feature.

section: s_dhcp_server

type: name

##### Enable ULA Prefix

###### ULA Prefix

Enter the ULA Prefix.

section: s_dhcp_server

type: name

###### ULA Prefix Length

Enter the ULA Prefix Length. The default is 64.

section: s_dhcp_server

type: name

Select the checkbox to enable the ULA Prefix feature.

section: s_dhcp_server

type: name

Select this option to assign IPv6 addresses to the computers in your LAN via RADVD.

section: s_dhcp_server

type: name

#### DHCPv6 Server

##### Starting/Ending IPv6 Address

Enter the starting/ending IPv6 address provided by the ISP.

section: s_dhcp_server

type: name

##### Address Lease Time

Enter the time duration in which an IPv6 address is leased to a client. The default value is 7200.

section: s_dhcp_server

type: name

Select this option to assign IPv6 addresses to the computers in your LAN via DHCPv6 Server.

section: s_dhcp_server

type: name

#### Site Prefix Type

##### Delegated

Select a WAN connection from the drop-down list to delegate the prefix by the DHCPv6 server from the ISP.

section: s_dhcp_server

type: name

##### Static

Enter a static IPv6 prefix and IPv6 site prefix length. The default length is 64.

section: s_dhcp_server

type: name

Select Delegated to get a prefix delegation from a WAN connection, or Static to designate an address prefix manually. Clients in LAN will generate an IPv6 address with this prefix.

section: s_dhcp_server

type: name

Client List

section: s_client_list

type: title

Displays the information of currently connected devices.

section: s_client_list

type: paragraph

## diagnostic · Diagnostic

Help key: diagnostic

The Diagnostics feature helps you run diagnostic test and troubleshoot your network connectivity problems.

section: s_diagnostic_tools

type: paragraph

#### Start

Click to run the diagnostication.

section: s_diagnostic_tools

type: name

Ping & Traceroute & Nslookup

section: s_diagnostic

type: title

This feature helps you run tests to diagnose network connectivity problems.

section: s_diagnostic

type: paragraph

#### To run a test

###### Ping

Tests the connectivity between the router and a tested host and measures the round-trip time.

section: s_diagnostic

type: name

###### Traceroute

Displays the route (path) that the router passes to reach a tested host and measures transit delays of packets across an Internet Protocol network.

section: s_diagnostic

type: name

###### Nslookup

Queries the Domain Name System (DNS) to obtain the mapping between a domain name and IP address, or other DNS records.

section: s_diagnostic

type: name

Choose a test operation

section: s_diagnostic

type: paragraph

2. Enter the IP address or domain name of a tested host.

###### Ping Count

Specifies the number of ping requests. It’s recommended to keep the default value.

section: s_diagnostic

type: name

###### Ping Packet Size

Specifies the size of ping packets. It’s recommended to keep the default value.

section: s_diagnostic

type: name

If you chose <b>Traceroute</b>, you can click <b>Advanced</b> to modify the settings below

section: s_diagnostic

type: paragraph

###### Traceroute Max TTL

Specifies the maximum number of test packet hops toward a destination. It’s recommended to keep the default value.

section: s_diagnostic

type: name

(Optional) If you chose <b>Ping</b>, you can click <b>Advanced</b> to modify the settings below

section: s_diagnostic

type: paragraph

4. Click <b>Start</b> to run the test.

section: s_diagnostic

type: step

Packet Capture

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_settings

type: title

This feature can capture the packets of the WAN interface and save the captured packets on the device or upload to the remote server.

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_settings

type: paragraph

#### To use Packet Capture

1. Enable Packet Capture Since some data packets may contain personal information (such as MAC, IP, etc., but will not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can later close it here, and the permission will be revoked).

2. Set password of your root account.If you're using default login password, please change it.

3. Set a Timeout duration after which Packet Capture will disable automatically.

4. Set the maximum file size of captured packets according to Maximum memory usage.

5. Select a WAN port to capture network packets.

6. Set the direction of network packets.

7. Set the filename of the capture file.

8. Select the storage path of the capture file.

9. Start capture.

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_settings

type: step

Packet Capture History

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_history

type: title

This table displays the history of capture and you can delete/upload/download the capture file.

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_history

type: paragraph

Remote File Server

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_upload

type: title

Settings of remote server, if you need to upload the capture file, please set your remote server URL,transaction protocol,username and password.

display: window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'

section: s_packet_capture_upload

type: paragraph

## diskSettings · USB Storage Device

Help key: diskSettings

This page displays details of all connected and mounted USB storage device.

type: paragraph

The Device Settings section displays the basic information of the USB storage device connected via the USB port. A USB flash disk usually has only one volume.

type: paragraph

The Modem Router will automatically active the first two connected USB storage devices or up to eight volumes in total.

type: paragraph

<strong>Supported USB Mass Storage:</strong> hard disk, flash disk or memory card reader.

type: paragraph

<strong>Supported File System Type:</strong> FAT32 and NTFS.

type: paragraph

<strong>Supported Volumes:</strong> Only two USB storage devices with up to eight volumes can be activated simultaneously. Up to four USB storage devices with eight volumes will be recognized.

type: paragraph

#### Scan

Usually, the router automatically detects any newly attached device. If not, click this button to scan and refresh the screen with the updated information.

type: name

#### Active

Note A gray area represents a volume that is disabled. You can click the area to share the specific volume.

type: name

#### Remove

Click this button to safely unmount the USB storage device before physically unplugging it from the USB port.<br><br>Note The Remove button only appears when the USB storage device is connected to the router. When the current volume is busy, you cannot remove the USB storage device.

type: name

## dmz · DMZ

Help key: dmz

The DMZ (Demilitarized Zone) host feature allows a local host to be exposed to the Internet for a special-purpose service, such as Internet gaming or video conferencing. Basically, the DMZ allows a single computer on your LAN to open all its ports. This computer needs to be configured with a static IP address and have its DHCP client feature disabled. When DMZ is enabled, the DMZ host is totally exposed to the Internet, which may bring some potential safety hazard to the computer. If DMZ is not in use, please disable it in time.

type: paragraph

#### To assign a computer or server to be a DMZ server

1. Select Enable DMZ.

2. In the DMZ Host IP Address field, enter the IP Address of a local computer to set up as the DMZ host.

3. Click Save.

type: step

## dpiQoS · QoS

Help key: dpiQoS

QoS (Quality of Service) allows you to prioritize specific devices and scenes.

type: paragraph

Devices and scenes set as high priority will run smoothly even when the network is crowded.

type: paragraph

Bandwidth Settings

type: title

Enter the exact download and upload bandwidth provided by your ISP.

display: $.DEVICE_CONFIG.supportQosDownBW

type: paragraph

Enter the exact upload bandwidth provided by your ISP.

display: !$.DEVICE_CONFIG.supportQosDownBW

type: paragraph

Entering a bandwidth that is too low or high may affect your QoS performance.

type: paragraph

Scene List

type: title

Use the apps in the prioritized scene, and you will receive a better internet experience.

type: paragraph

<strong>Note:</strong><br>When multiple scenes are used at the same time, only the scene with the highest priority will be accelerated.

type: paragraph

#### Games

Boosts online gaming speeds. You can play games on Xbox, PlayStation, the Steam platform and more without lag, even when there's heavy traffic on the network.

type: name

#### Streaming & Media

Ensures a better video streaming experience. You can watch YouTube, Netflix, Amazon Video and more without buffering even when there's heavy traffic on the network.

type: name

#### Social

Ensures faster network speeds for web browsing. Twitter, Facebook, Instagram, Tumblr and more will stay fast even when there's heavy traffic on the network.

type: name

#### Online Conference

Ensures better call quality when communicating online. You can enjoy Teams, Zoom, Webex, Slack calls and more even when there's heavy traffic on the network.

type: name

#### File Transfer

Enjoy faster network speeds for file transferring. Google Drive, iCloud, OneDrive, MEGA and more will stay fast even when there's heavy traffic on the network.

type: name

#### Custom

Create a custom scene and add your frequently used apps to it, then you will get a better online experience.

type: name

Client List

type: title

In the same scenario, these clients will be prioritized to accelerate speeds.

type: paragraph

## dslcfg · DSL Settings

Help key: dslcfg

#### DSL Modulation Type/Annex Type

Select a DSL modulation type/annex type from the drop-down list. Do not change the default settings unless necessary.

type: name

#### Bit Swap

Select this checkbox to enable the Bit Swap feature. With bit-swapping, the router can swap bits around different channels, allowing it to robustly adapt to changing telephone line conditions.

type: name

#### SRA

Select this checkbox to enable the SRA (Seamless Rate Adaptation) feature that prevents ADSL data rate interference caused by the cross-talk between telephone lines.

type: name

#### SOS/ROC

Select this checkbox to enable the SOS (Save Our Showtime)/ROC (Robust Overhead Channel) functions. These functions can improve the stability of a VDSL2 line by preventing dropouts due to sudden large noise bursts, ensuring reliable connections to the Internet. If your ISP implements these functions, you can enable this option to get a more stable DSL connection.

display: INCLUDE_ROC_SOS

type: name

#### 35b DSLAM Compatibility

Select this checkbox to enable the 35b DSLAM Compatibility function. This function can solve the problem that the link rate is lower than standard caused by the use of non-standard 35b DSLAM. Note: The training time may become longer in some cases, so this function is disabled by default.

display: INCLUDE_ECONET_VDSL_35B_COMPAT

type: name

#### G.INP

Select this checkbox to enable the G.INP (Impulse Noise Protection) feature that offer impulse noise protection for DSL transceivers.

display: INCLUDE_DSL_G_INP

type: name

#### Optimize Network Latency:

Enabling this option can reduce latency, but it may also cause network instability. If you experience instability after enabling it, please disable this option.

display: INCLUDE_GINP_LATENCY_OPTIMIZE

type: name

## eDNS0 · eDNS0

Help key: eDNS0

DNS Caching will be disabled, when eDNS0 is enabled.

section: s_edns0

type: paragraph

## easyDiag · Connection Diagnostic

Help key: easyDiag

This page helps you with connection diagnosis. Click Start Full Diagnostic for a simultaneous diagnostic of Physical Connections, Management Service, Internet Service, and IPTV Service. You can diagnose each of them separately.

type: paragraph

## easyFireWall · Firewall

Help key: easyFireWall

This page allows you to enable/disable the firewall function. Firewall function allows you to add custom rules based on Firewall Level rules to block or allow certain access. For more detailed configuration, go to Advanced->Security->Firewall.

type: paragraph

## easyLocalAccess · Local Access

Help key: easyLocalAccess

This feature allows local devices to access and manage the router. By default, all local devices can access and manage the router via HTTP.

type: paragraph

You can change the local ports used by your device from this page.<br />The changes you will make may cause you to have trouble accessing the device or some of the features that are working with the old settings.<br />If you're not sure, do not change the current settings.

type: paragraph

#### To change the local management settings

1. Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.

2. Keep the Port for HTTP and Port for HTTPS as the default settings.

3. Click Save.

4. Now you can manage the router via HTTP (http://tplinkmodem.net) or/and HTTPS (https://tplinkmodem.net).

type: step

## easyMode · Easy Bridge

Help key: easyMode

This page allows you to change your internet connection from PPPoE to Bridge mode.Please make sure you want to change that settings.If you don't know how to use "Bridge Mode",please do not change the setting or else you'll be losing your internet access.

type: paragraph

## easyPortMapping · Port Forwarding

Help key: easyPortMapping

In this page, you can make port mapping easily.

type: paragraph

Note: Port Forwarding can be configured only when there is an available interface. If the external port is already used for Remote Management or CWMP, Virtual Server will not take effect.

type: paragraph

## easyRemoteAccess · Remote Access

Help key: easyRemoteAccess

The Remote Management feature allows remote devices to access and manage the router. By default, all remote devices cannot access and manage the router.

type: paragraph

#### To set up Remote Management

1. Enable Remote Management if you want to allow Remote Management via HTTPS, or enable Remote Management and then disable Remote Management via HTTPS if you want to allow Remote Management via HTTP.

2. Keep the Port as the default setting.

3. Click Save.

4. Now you can remotely manage the router via the address displayed under Manage This Router via the Address.

type: step

## ecocfg · ECO Mode

Help key: ecocfg

ECO Mode lowers the energy consumption of your device by temporarily reducing the performance of certain functions when your network is idle. Smart Mode allows you to have your device enter or exit ECO Mode automatically. You can also manually set ECO Mode Schedule for the device.

type: paragraph

#### Off

Turn off ECO Mode.

type: name

#### Smart

When turned on, the device will be in Smart Mode 24/7, without ECO Mode Schedule. Based on current user network activity and the device’s status, the device intelligently determines whether to enter ECO Mode for each function. Smart Mode greatly improves power saving while ensuring user experience.

type: name

#### Standby Mode

In this mode, all functions of the device will run with the minimal performance to achieve the best power saving effect. You can set effective time for this mode via schedules.

type: name

#### Custom Mode

In this mode, you can adjust each function module’s performance. You can set effective time for this mode via schedules.

type: name

#### Features Settings

You can choose functions that require turning on ECO Mode. In Smart Mode, WAN Port and 5G & 6G Network are not available for ECO Mode. In Standby Mode, the device will automatically set Wi-Fi Performance, 5G & 6G Network, WAN Port, LAN Port and LED to ECO Mode. Users are only allowed to set the energy-saving mode of USB and VoIP. In Custom Mode, users can adjust each function module’s performance.

type: name

#### Effective Time

In Standby Mode and Custom Mode, you can set a time period during which the device is in ECO Mode via schedules.

type: name

#### Always

When selected, your device will be always in ECO Mode.

type: name

#### Custom Days

Users can set ECO Mode active times for devices in ECO Mode by clicking <b>Set & Check schedule</b>. In the schedule, in units of 30 minutes, users can set ECO Mode schedule by selecting wanted time period.

type: name

#### Mode on Non-schedule Time

The power-saving mode adopted by the device on non-schedule time when selected Custom Days. Off indicates turning off ECO Mode on non-schedule time. Smart indicates turning on Smart Mode on non-schedule time.

type: name

#### Skip current(next) schedule

Click this button will skip current schedule or next schedule. That is, in current schedule or next schedule, the device will adopt the powering-mode that effective for Mode on Non-schedule Time. This button will reappear when the skipped schedule ends and there is a schedule for the rest of the day or for the next day (from 0:00 AM).

type: name

## ethWan · Internet Setup

Help key: ethWan

You can set up an Internet connection and modify settings in the existing connection on this page.

type: paragraph

<br><br>Select the Internet Connection Type and enter the corresponding parameters.

type: paragraph

#### VLAN ID

Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.

type: name

#### Priority (0-7)

Enter the priority value provided by your internet service provider.

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

type: name

#### Multicast VLAN (1 - 4094)

Enter the multicast VLAN ID provided by your internet service provider.

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

type: name

Advanced Internet Config

type: title

You can enable PPPoE Internet, and set the PPPoE username prefix and suffix.

type: paragraph

#### Enable PPPoE Internet Domain

When enabled, you can set the PPPoE username prefix and suffix.

type: name

#### PPPoE Username Prefix

You can set the PPPoE username prefix.

type: name

#### PPPoE Username Suffix

You can set the PPPoE username suffix.

type: name

WAN Lock

display: $.userType == 'Admin'

type: title

When enabled, you can specify the IP range that is allowed to access the internet. If the IP obtained after the WAN dial-up is within the range, the connection can access the internet. If it is not within the range, the connection will be disabled.

display: $.userType == 'Admin'

type: paragraph

WAN Mode Config

display: INCLUDE_WAN_MODE_CONFIG == 1

type: title

Set WAN access mode 

display: INCLUDE_WAN_MODE_CONFIG == 1

type: paragraph

#### Select WAN Mode

Select a WAN access mode, such as EWAN or DSL, Auto will detect the WAN access mode after powering on.

display: INCLUDE_WAN_MODE_CONFIG == 1

type: name

#### Connected WAN Type

Display the current type of WAN that is connected.

display: INCLUDE_WAN_MODE_CONFIG == 1

type: name

Default Gateway

display: INCLUDE_DEFAULT_GATEWAY == 1

type: title

Set the mode of default gateway for IPv4 and IPv6

display: INCLUDE_DEFAULT_GATEWAY == 1

type: paragraph

#### Default Gateway

Auto The device automatically selects the prior connection (such as Ewan and MBB , MBB is prior).

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### WAN Priority

Created WAN connection entry name Specify a created Internet type connection as the default route.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### DNS lookup

Set the DNS lookup domain name for networking detection.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### IPv4 Ping

Set the IPv4 address of networking detection Ping.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### IPv6 Ping

Set the IPv6 address of networking detection Ping.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

Internet Connection Type Dynamic IP

type: title

Select this type if you are provided with a DHCP server connection by the ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Default Gateway

These parameters are automatically assigned by the DHCP server from the ISP.

type: name

#### Renew

Click to get new IP parameters from the DHCP server.

display: INCLUDE_ETHERNET_MULTI_WAN == 0

type: name

#### Release

Click to release all IP addresses assigned by the DHCP server.

display: INCLUDE_ETHERNET_MULTI_WAN == 0

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Default Gateway

These parameters are automatically assigned by the DHCPv6 server from the ISP.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Get IP Using Unicast DHCP

Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.

type: name

##### Use the Following DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

##### Host Name

Enter a value into this field to specify the host name of the router.

type: name

type: name

Internet Connection Type Static IP

type: title

Select this type if you are provided with a specific (fixed) IP address, subnet mask, default gateway, and DNS parameters by your ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Default Gateway/Primary DNS/Secondary DNS

Enter the information provided by your ISP.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Default Gateway/Primary DNS/Secondary DNS

Enter the information provided by your ISP.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type PPPoE

type: title

Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.

type: paragraph

#### Enable Internet Domain

Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername

type: name

#### Username/Password/Confirm Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

type: name

#### Secondary Connection (Dynamic IP or Static IP)

##### Dynamic IP

Select this if the IP address and Subnet Mask are assigned automatically by your ISP.

type: name

##### Static IP

Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.

type: name

type: name

#### Connection Mode

##### Auto

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

type: name

##### On Demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

type: name

##### Manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

type: name

#### Authentication Type

##### Auto

If Auto (default), the router automatically determines the authentication type used by the ISP.

type: name

##### PAP

If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.

type: name

##### CHAP

If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.

type: name

##### MS-CHAP

If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.

type: name

Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.

type: name

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### Service Name/Access Concentrator Name

By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.

type: name

##### MTU Size

<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.

type: paragraph

The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use the IP Specified by ISP

If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.

type: name

##### Echo Request Interval

Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.

type: name

##### Use the Following DNS Addresses

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use the IPv6 Addresses Specified by ISP

If the ISP provides the specific (fixed) IPv6 addresses, enable Use the IPv6 Addresses Specified by ISP and enter the addresses into the ISP Specified IPv6 Address and ISP Specified IPv6 Gateway fields.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type Bridge

type: title

Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.

type: paragraph

Internet Connection Type L2TP/PPTP

display: INCLUDE_PPTP || INCLUDE_L2TP

type: title

#### L2TP/PPTP

Select this type if you connect to an L2TP/PPTP VPN Server and are provided with a username, password, and IP Address/Domain Name of the server by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### IP Address/Primary DNS

These parameters will be automatically assigned by the DHCP server from your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Secondary Connection (Dynamic IP or Static IP)

##### Dynamic IP

Select this if the IP address and Subnet Mask are assigned automatically by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Static IP

Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### VPN Server IP/Domain Name

Enter the VPN server's IP address or domain name provided by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is 1460 Bytes(1420 for PPTP). Do not change the default MTU size unless required by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Connection Mode

##### Always On

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Connect on demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Connect manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button.This mode also supports the Max Idle Time function. Enter a Max Idle Time (in minutes) to specify the maximum time the Internet connection can be inactive before it is terminated. The default value is 15 minutes. If you want the Internet connection remains active at all time, enter 0 (zero).

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

MAC Clone

type: title

Select the appropriate MAC Clone method as you need.

type: paragraph

#### Do NOT Clone MAC Address

Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.

type: name

#### Clone Current Computer MAC Address

Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.

type: name

#### Use Custom MAC Address

Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.

type: name

Interface Binding

type: title

Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.

type: paragraph

Flow Control

display: INCLUDE_FLOW_CONTROL

type: title

With this option enabled, when a device gets overloaded it will send a PAUSE frame to notify the peer device to stop sending data for a specified period of time, thus avoiding the packet loss caused by congestion.

display: INCLUDE_FLOW_CONTROL

type: paragraph

## firewall · Firewall

Help key: firewall

SPI (Stateful Packet Inspection) Firewall prevents cyber attacks and validates the traffic that is passing through the router based on the protocol. By default, this feature is enabled.

display: INCLUDE_FIREWALL_LEVEL == 0

section: s_spi_firewal

type: paragraph

##### High

High-level firewall allows outgoing HTTP, HTTPS, SMTP, POP3, IMAP, and SSH service connections, and silently drops unknown incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1

section: s_firewall_level

type: name

##### Medium

Medium-level firewall allows all outgoing connections, and silently drops unknown incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1

section: s_firewall_level

type: name

##### Low

Low-level firewall allows all outgoing connections and incoming connections.

display: INCLUDE_FIREWALL_LEVEL == 1

section: s_firewall_level

type: name



display: INCLUDE_FIREWALL_LEVEL == 1

section: s_spi_firewal

type: paragraph

Firewall Rule

section: s_firewall_rule

type: title

Firewall Rule allows you to add custom rules based on Firewall Level rules to block or allow certain access. These rules can be configured for the following options: internal device, external device, protocol, effective time, interface, direction, and action.

section: s_firewall_rule

type: paragraph

#### To add an entry:

1. Toggle On Service Filtering.

2. Click Add.

3. Select the type of service and the options will be automatically filled in. If the type of service you want is not listed, select "Custom" and enter the information manually.

4. Select the internal host and external host to be restricted, which can be specified by IP address/MAC address and URL keyword.

5. Click the <span class="table-grid-icon clock-icon"></span> icon to specify the time when the rule takes effect.

6. Select the protocol, interface, direction and action.

7. Enable this entry.

8. Click OK.

section: s_firewall_rule

type: step

Note If you want to disable this entry, click the <span class="table-grid-icon enable-icon"></span> icon.

section: s_firewall_rule

type: paragraph

## folderSharing · USB Storage Device

Help key: folderSharing

This feature allows you to share USB storage devices among different clients in the local area network or through the Internet.

type: paragraph

Sharing Account

section: s_sharing_account

type: title

#### Account

You can either select <b>Use Default Account</b> to login to the shared files and folders or <b>Use New Account</b> and enter the following to create a new user account.

section: s_sharing_account

type: name

#### Username/Password

##### Username

The usename should be up to 15 characters containing letters, numbers and/or underline strings. These fields are case-sensitive.

section: s_sharing_account

type: name

##### Password

The password must consist of letters, numbers, and special characters, including at least two of types. It's length must be 8 to 32 and it cannot contain spaces or consecutive same characters.

section: s_sharing_account

type: name

section: s_sharing_account

type: name

Click <b>Save</b> to save the account settings.

section: s_sharing_account

type: paragraph

Sharing Settings

section: s_sharing_settings

type: title

#### Network/Media Server Name

Displays the name used to access the connected USB storage device.

section: s_sharing_settings

type: name

#### Enable

Select the checkbox(es) to enable the corresponding access method(s).

section: s_sharing_settings

type: name

#### Access Method

##### Media Server

Select this option to allow users on your network to view photos, play music, and watch movies on your shared UBS storage device from DLNA-supported devices such as computers, mobile devices, and game consoles (PS2/3).

display: INCLUDE_USB_MEDIA_SERVER

section: s_sharing_settings

type: name

##### Network Neighborhood

Select this option to allow users on your network to access the shared contents via the address shown under the Access Address column.

section: s_sharing_settings

type: name

##### FTP

Select this option to enable the FTP server feature that allows FTP clients and users on your network to access the USB storage device via the FTP address shown under the Access Address column. To change the FTP server's port, enter a new port number and click <b>Save</b> to apply the changes.

section: s_sharing_settings

type: name

##### FTP (Via Internet)

Select this option to allow FTP clients and users to remotely access, download and upload files to the shared USB storage device through FTP over the Internet.

section: s_sharing_settings

type: name

##### HTTP

Select this option to enable the http access method that allows clients and users on your network to access the USB storage device via a browser with the http address shown under the Address column. To change the http server's port, enter a new port number and click <b>Save</b> to apply the changes.

display: INCLUDE_STORAGE_HTTP_SERVICE

section: s_sharing_settings

type: name

##### HTTP (Via Internet)

Select this option to allow http clients and users to remotely access, download and upload files to the shared USB storage device through http over the Internet.

display: INCLUDE_STORAGE_HTTP_SERVICE

section: s_sharing_settings

type: name

##### HTTPS

Select this option to enable the https access method that allows clients and users on your network to access the USB storage device via a browser with the https address shown under the Address column. To change the https server's port, enter a new port number and click <b>Save</b> to apply the changes.

display: INCLUDE_STORAGE_HTTP_SERVICE

section: s_sharing_settings

type: name

##### HTTPS (Via Internet)

Select this option to allow https clients and users to remotely access, download and upload files to the shared USB storage device through https over the Internet.

display: INCLUDE_STORAGE_HTTP_SERVICE

section: s_sharing_settings

type: name

There are four methods to access the shared USB storage device.

section: s_sharing_settings

type: name

#### Access Address

Displays the address used to access the shared USB storage device.

section: s_sharing_settings

type: name

#### Port

Displays the port number of the FTP server.

section: s_sharing_settings

type: name

Folder Sharing

section: s_folder_sharing

type: title

This function allows you to customize how to share content on the USB storage device.

section: s_folder_sharing

type: paragraph

#### Share All

Toggle On to share all files and folders or Off to only share the selected folders.

section: s_folder_sharing

type: name

#### Enable Authentication

Toggle On to enable authentication which requires the users to enter a valid username and password to access all the shared folders.

section: s_folder_sharing

type: name

#### To share a new folder

1. Disable Share All and click Add.

2. Select the folder to share in the Volume Name drop-down list.

3. Click Browse and select the path to the folder to be shared.

4. Specify a name for the folder as you like in the Folder Name field.

Enable Authentication Select the checkbox to enable authentication for this folder sharing, and you will be required to use a username and password to access the folder.

section: s_folder_sharing

type: paragraph

Enable Write Access If you select this checkbox, network clients can modify this folder.

section: s_folder_sharing

type: paragraph

Enable Media Sharing Select this checkbox to enable media sharing for this folder, and you can view photos, play music and watch movies stored in this folder directly from DLNA-supported devices.

section: s_folder_sharing

type: paragraph

Decide the way you share the folder

section: s_folder_sharing

type: paragraph

6. Click Save.

section: s_folder_sharing

type: step

Note <br>1. The router can share eight volumes at most. You can click the bulb icon on the page to detach the corresponding volume you do not need to share. <br>2. For the comprehensive guide, please refer to the User Guide on the product's support page.

section: s_folder_sharing

type: paragraph

## gameAcc · Game Acceleration

Help key: gameAcc

Game Acceleration allows you to manage the traffic priority, and minimizes network congestion for your game devices.

type: paragraph

#### To Manage Game Acceleration for the Network

1. Enable <b>QoS</b>. Then enter the upload and download bandwidths provided by your ISP.

2. Find your desired device in the Device Priority list, and prioritize the device using the <b>button</b>.

display: $.DEVICE_CONFIG.supportQosDownBW

type: step

#### To Manage Game Acceleration for the Network

1. Enable <b>QoS</b>. Then enter the upload bandwidth provided by your ISP.

2. Find your desired device in the Device Priority list, and prioritize the device using the <b>button</b>.

display: !$.DEVICE_CONFIG.supportQosDownBW

type: step

#### Standard

All online activities are given equal priority on your network.

type: name

#### Games

Boosts online gaming speeds. You can play games on Xbox, PlayStation, the Steam platform and more without lag, even when there's heavy traffic on the network.

type: name

#### Streaming & Media

Ensures a better video streaming experience. You can watch YouTube, Netflix, Amazon Video and more without buffering even when there's heavy traffic on the network.

type: name

#### Social

Ensures faster network speeds for web browsing. Twitter, Facebook, Instagram, Tumblr and more will stay fast even when there's heavy traffic on the network.

type: name

#### Online Conference

Ensures better call quality when communicating online. You can enjoy Teams, Zoom, Webex, Slack calls and more even when there's heavy traffic on the network.

type: name

#### File Transfer

Enjoy faster network speeds for file transferring. Google Drive, iCloud, OneDrive, MEGA and more will stay fast even when there's heavy traffic on the network.

type: name

#### Custom

Allows you to manually set the priority of each online activity type.

type: name

Device Priority

type: title

Displays QoS priority info.

type: paragraph

#### Type

Displays the type of the online devices.

type: name

#### Information

Displays the basic info of the online devices, including hostname, MAC address, and client IP address.

type: name

#### Real-time Rate

Displays the real-time network speed of the online devices, including the upload and download speeds.

type: name

#### Device Priority

View and manage the priority of the online devices.

type: name

#### Timing

View and manage the device priority schedule and the remained time of online devices.

type: name

<b>Note</b><br>To make <b>Device Priority</b> take effect, you need to enable QoS first.

type: paragraph

## gameDetec · Game Detector

Help key: gameDetec

Test ping to video game servers in real time to improve your gaming experience. All game titles, logos, and brands are the property of their respective owners. Use of these titles, logos, and brands does not imply endorsement.

type: paragraph

## gamePanel · Game Panel

Help key: gamePanel

Displays gaming info on this page. Click each overview graph for the details.

type: paragraph

#### Network Traffic

Displays the real-time network traffic of the router's WAN, including upload and download speeds.

type: name

#### Performance

Displays the real-time performance of the router, including the CPU load, memory usage, and CPU core number.

type: name

Game Dashboard

type: title

#### Configuration Guidelines

Note: You can set up appropriate game boosting features based on your needs. <br> 1. For PC games, it is recommended to set up Game LAN Port, Game Application Boost, and Game Server Acceleration. <br> 2. For game consoles, it is recommended to set up Game LAN Port, and Game Virtual Servers. <br> 3. For mobile games, it is recommended to set up Game Application Boost. <br> 4. Game LAN Port takes effect only when the gaming device is properly connected to the router via a wired connection. <br> 5. If you have multiple gaming devices, you can go to Game Center > Game Acceleration and turn on Device Priority to prioritize internet traffic for all of them.

type: name

#### Boosting Games

Displays accelerating games. Click a game to see each device’s name and IP Address.

type: name

#### Boosting Devices

Displays accelerating devices and total number of devices. Click a device to see the device name, IP Address, MAC Address and real-time upload and download speed. Click <b>+ New</b>, and jump to Game Acceleration to manage devices.

type: name

## gamePort · Game LAN Port

Help key: gamePort

View and manage your router's physical game port on this page.

type: paragraph

<b>Note</b><br>Devices connected to the router's physical game port will be automatically prioritized. This function is based on QoS, please enable QoS first.

type: paragraph

## gameStat · Game Statistic

Help key: gameStat

Displays statistics for recently played games. Click a game to display each device’s traffic, start time, and duration, as well as the total traffic and time consumed by all devices in the game.

type: paragraph

## gre · GRE Tunnel

Help key: gre

The GRE (Generic Routing Encapsulation) Tunnel feature allows you to establish a GRE tunnel to another network or host, and the tunnel will encapsulate the data using GRE protocol.

type: paragraph

#### To add a new GRE Tunnel:

1. Click Add.

2. Set a remote endpoint to create a GRE Tunnel.

3. (Optional) Set a static routing for this GRE Tunnel.

4. Click OK to save.

type: step

## group · Interface Grouping

Help key: group

Virtual LAN (VLAN) is a group of devices on one or more LANs that are configured so that they can communicate as if they were attached to the same LAN. Because VLANs are based on logical instead of physical connections, it is very flexible for user/host management, bandwidth allocation and resource optimization.

type: paragraph

#### Enable VLAN

Select the checkbox to enable the Virtual LAN feature.

type: name

The table displays details of all configured VLANs.

type: paragraph

#### To add a new interface group

1. Click <b>Add</b>.

2. Create a group name.

3. Select available LAN interface(s) for the new group.

4. Select the available WAN interface(s) for the new group.

5. Select <b>Enable Group Isolation</b> if you want to isolate this group from your network. Devices within this group will be able to communicate with each other but not with the devices from other groups. This option is disabled by default.

6. Click <b>Save</b>.

type: step

## internetLock · Internet Lock

Help key: internetLock

When enabled, you can specify the DNS used to lock the Internet. If the DNS obtained after the WAN dial-up is the specified DNS server, the device is allowed to connect to the internet; otherwise, it is not allowed to connect.

display: $.userType == 'Admin'

type: paragraph

## iotNetwork · IoT Network

Help key: iotNetwork

Create a dedicated wireless network for your IoT devices (e.g. smart lights, security cameras) to enable centralized management and network isolation for improved security.

type: paragraph

#### Band: 2.4GHz / 5GHz

Tap the respective button to enable the IoT network on the 2.4GHz or 5GHz band.

type: name

#### Enable

Toggle the switch to activate the IoT network.

type: name

#### Network Name (SSID)

Either use the default IOT SSID or create a new name (up to 32 characters).

type: name

#### Hide SSID

Select this checkbox if you want to hide the IOT SSID from the Wi-Fi network list.

type: name

#### Security 

##### WiFi Security off

No password protection. High security risk. Not recommended.

type: name

##### WPA-PSK + WPA2-PSK

For legacy devices. Lower security, limits speed and disables WPS.

type: name

##### WPA2-PSK [AES]

High security and wide compatibility. Standard for most scenarios.

type: name

Select an encryption mode to protect your wireless network. The default WPA2+WPA3 mixed mode is recommended for balanced security and compatibility.

type: name

#### Password

Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).

type: name

## ipPassthrough · IP Passthrough

Help key: ipPassthrough

#### IP Passthrough Switch

DHCP and firewall will fail after opening IP Passthrough function.

type: name

#### Specified Port

Assign the obtained IP address to the specified device connected to the port you choose.

type: name

#### Specified MAC

Assign the obtained IP address to the specified MAC device.

type: name

## ipsec · IPSec VPN

Help key: ipsec

With IPSec VPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.

type: paragraph

#### Dead Peer Detection

Dead Peer Detection (DPD) is a method of detecting a dead Internet Key Exchange (IKE) peer. DPD is used to reclaim the lost resources in case a peer is found dead and it is also used to perform IKE peer failover. Toggle On to enable the Dead Peer Detection feature.

type: name

The table displays information of all configured IPSec VPNs on the router.

type: paragraph

#### To establish an IPSec VPN

1. Click Add.

###### IPSec Connection Name

Enter a name for the IPSec VPN connection.

type: name

###### IP Protocol

Select the IP protocol of the ipsec VPN.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Remote IPSec Gateway Address (URL)

Enter the destination gateway IP address which is the public WAN IP or Domain Name of the remote VPN server endpoint.

display: !window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Remote IPSec Gateway Address (URL)

Enter the destination gateway IP address(ipv4/ipv6) which is the public WAN IP or Domain Name of the remote VPN server endpoint.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Tunnel access from local IP addresses

Select Subnet Address if you want the whole LAN to join the VPN network, or select Single Address if you want a single IP to join the VPN network.

type: name

###### IP Address for VPN

Enter the IP address of your LAN.

display: !window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### IP Address for VPN

Enter the IP address(ipv4/ipv6) of your LAN.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Subnet Mask

Enter the subnet mask of your LAN.

type: name

###### Site Prefix Length

Enter the ipv6 address prefix length.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Tunnel access from remote IP addresses

Select Subnet Address if you want the whole remote LAN to join the VPN network, or select Single Address if you want a single IP to join the VPN network.

type: name

###### IP Address for VPN

Enter the IP address of the remote LAN.

display: !window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### IP Address for VPN

Enter the IP address(ipv4/ipv6) of the remote LAN.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Subnet Mask

Enter the subnet mask of the remote LAN.

type: name

###### Site Prefix Length

Enter the ipv6 address prefix length.

display: window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']

type: name

###### Key Exchange Method

Select Auto (IKE) or Manual to be used to authenticate IPSec peers.

type: name

###### Authentication Method

Select Pre-Shared Key (recommended).

display: !window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']

type: name

###### Authentication Method

Select Public Key (recommended).

display: window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']

type: name

###### Pre-Shared Key

Create a pre-shared key to be used for authentication.

type: name

###### Public Key (X.509 Certificate)

Create a public key signatures to be used for authentication.

display: window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']

type: name

###### Local CA Certificate

Download the local CA certificate file, and import into the remote DUT.

display: window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']

type: name

###### Remote CA Certificate

Upload the remote CA certificate file.

display: window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']

type: name

###### Perfect Forward Secrecy

Select Enable (or Disable) the Perfect Forward Secrecy (PFS) as an additional security protocol for the pre-shared key.

type: name

Configure the parameters according to the following explanation.

type: paragraph

==Phase 1==

type: title2

###### Mode

Select <b>Main</b> to configure the standard negotiation parameters for IKE phase1. Select <b>Aggressive</b> to configure IKE Phase 1 of the VPN Tunnel to carry out negotiation in a shorter amount of time. (Not Recommended as it is less secure.)

type: name

###### Local Identifier Type

Select the local Identifier type for IKE negotiation. Local WAN IP uses an IP address as the identifier in IKE negotiation. FQDN (Fully Qualified Domain Name) uses a username as the identifier.

type: name

###### Local Identifier

The local identifier will be auto-populated if <b>Local WAN IP</b> is selected. If <b>FQDN</b> is selected, enter a username of the local device to be used as the indentifier for IKE negotiation.

type: name

###### Remote Identifier Type

Select the remote Identifier type for IKE negotiation. Remote WAN IP uses an IP address as the identifier in IKE negotiation. FQDN uses a username as the identifier.

type: name

###### Remote Identifier

The remote gateway IP address will be auto-populated if <b>Remote WAN IP</b> is selected. If <b>FQDN</b> is selected, enter a username of the remote peer to be used as the identifier for IKE negotiation.

type: name

###### Encryption Algorithm

###### DES

DES (Data Encryption Standard) encrypts a 64-bit block of plain text with a 56-bit key.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### 3DES

Triple DES, encrypts a plain text with 168-bit key.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

Select one of the following encryption algorithm for IKE negotiation.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### Encryption Algorithm

###### AES128

Uses the AES algorithm and 128-bit key for encryption.

type: name

###### AES192

Uses the AES algorithm and 192-bit key for encryption.

type: name

###### AES256

Uses the AES algorithm and 256-bit key for encryption.

type: name

Select one of the following encryption algorithm for IKE negotiation. All AES algorithms are based on AES_CBC.

display: window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### Integrity Algorithm

###### MD5

MD5 (Message Digest Algorithm) takes a message of arbitrary length and generates a 128-bit message digest.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### SHA1

SHA1 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a 160-bit message digest.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### SHA2

SHA2 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a message digest of at least 256 bits.

display: window['INCLUDE_SEC_IPSEC_ALGO']

type: name

Select one of the following integrity algorithm for IKE negotiation.

type: name

###### Diffie-Hellman Group for Key Exchange

Select the Diffie-Hellman group to be used in key negotiation Phase 1. The Diffie-Hellman Group sets the strength of the algorithm in bits.

type: name

###### Key Lifetime

Enter the period of time (in seconds) to pass before establishing a new IPSec security association (SA) with the remote endpoint. The default value is 3600.

type: name

==Phase 2==

type: title2

###### Encryption Algorithm

###### DES

DES (Data Encryption Standard) encrypts a 64-bit block of plain text with a 56-bit key.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### 3DES

Triple DES, encrypts a plain text with 168-bit key.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

Select one of the following encryption algorithm for IKE negotiation.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### Encryption Algorithm

###### AES128

Uses the AES algorithm and 128-bit key for encryption.

type: name

###### AES192

Uses the AES algorithm and 192-bit key for encryption.

type: name

###### AES256

Uses the AES algorithm and 256-bit key for encryption.

type: name

Select one of the following encryption algorithm for IKE negotiation. All AES algorithms are based on AES_CBC.

display: window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### Integrity Algorithm

###### MD5

MD5 (Message Digest Algorithm) takes a message of arbitrary length and generates a 128-bit message digest.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### SHA1

SHA1 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a 160-bit message digest.

display: !window['INCLUDE_SEC_IPSEC_ALGO']

type: name

###### SHA2

SHA2 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a message digest of at least 256 bits.

display: window['INCLUDE_SEC_IPSEC_ALGO']

type: name

Select one of the following integrity algorithm for IKE negotiation.

type: name

###### Diffie-Hellman Group for Key Exchange

Select the Diffie-Hellman group to be used in key negotiation Phase 2. The Diffie-Hellman Group sets the strength of the algorithm in bits.

type: name

###### Key Lifetime

Enter the period of time (in seconds) to pass before establishing a new IPSec security association (SA) with the remote endpoint. The default value is 3600.

type: name

Configure the advanced settings according to the following explanation. We recommend that you keep the default settings. If you want to change these settings, make sure that both VPN server endpoints use the same Encryption Algorithm, Integrity Algorithm, Diffie-Hellman Group and Key Lifetime in both phase1 and phase2.

type: paragraph

4. Click Save.

type: step

Note For the comprehensive guide, please refer to the User Guide on the product's support page.

type: paragraph

## iptv · IPTV Settings

Help key: iptv

The IPTV (Internet Protocol Television) feature allows you to use IPTV service when you buy one. You can specify a LAN port for IPTV to separate IPTV from Internet surfing, guaranteeing you a high quality of video streaming and a high speed of Internet surfing.

type: paragraph

#### To set up IPTV

1. Enable IPTV.

2. Select the DSL Modulation Type according to your network environment.

3. Specify a LAN port for IPTV connection and connect the set-top box to this port.

4. If you select VDSL modulation type, enable VLAN and set the VLAN ID. If you select ADSL, fill in the PVC parameters (VPI and VCI). Both VLAN ID and PVC parameters are provided by your IPTV service provider.

5. Click Save.

type: step

Note Configurations needed on the router is done now! You may need other configurations on your set-top box before enjoying your TV.

type: paragraph

## ipv6Firewall · IPv6 Firewall

Help key: ipv6Firewall

IPv6 Firewall protects your IPv6 network by preveting access from the internet. However, when you are hosting a service, such as a file sharing server in your local network, you can choose to allow access to the server from the internet by adding entries on this page. This feature is available only when you've set up an IPv6 connection.

type: paragraph

#### To add an entry

1. Click Add.

2. Select an interface name from the drop-down list. Interface names are names of the internet connections you have set up.

3. Click View Existing Applications to select a service from the list to automatically populate the  Port field with an propriate port number. It is recommended to keep the default Port if you are unsure about which one to use. If the service is not listed, manually enter the Service Type and the Port number (e.g., 21 or 21-25).

4. select the local host device running the service. Enter its global IPv6 address in the Global IPv6 Address field.

5. Select a protocol for the service from the drop-down list.

6. Select Enable This Entry.

7. Click OK.

type: step

#### Note

1. If you want to disable this entry, click the Bulb icon.<br>2. If the local host device hosts more than one type of available service, you need to create a rule for each service. Please note that ports should NOT be used by multiple services.

type: paragraph

## ipv6Tunnel · IPv6 Tunnel

Help key: ipv6Tunnel

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently.

type: paragraph

#### IPv6 Tunnel

Select the checkbox to enable IPv6 Tunnel.

type: name

#### Tunneling Mechanism

##### DS-Lite

###### WAN Connection

Select a WAN connection from the drop-down list. Only the connected and non-bridging IPv6 connection are shown here.

type: name

###### Configuration Type

Select a configuration type for DS-Lite mechanism. Select <b>Auto</b> to obtain the Remote IPv6 Address automatically or <b>Manual</b> to enter the IPv6 information provided by your ISP.

type: name

###### Remote IPv6 Address

Enter the IPv6 address of the remote node.

type: name

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### WAN Connection

Select a WAN connection from the drop-down list. Only the connected and non-bridging IPv4 connection are shown here.

type: name

###### Configuration Type

Select a configuration type for 6rd mechanism. Select <b>Auto</b> to obtain the following parameters automatically or <b>Manual</b> to enter the 6rd information provided by your ISP. If you select <b>Auto</b>, make sure that a Dynamic IP connection is selected under the <b>WAN Connection</b>.

type: name

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

###### WAN Connection

Select a WAN connection from the drop-down list.

type: name

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

Select one of the mechanisms below for IPv6 Tunneling

type: name

## iqosSettings · QoS

Help key: iqosSettings

QoS (Quality of service) allows you to specify the priority of traffic and minimizes the impact of network congestion.

type: paragraph

To set up QoS for the network

type: title

1. Enable <b>QoS</b>.

2. Choose the <b>Line Type</b> of your router’s internet connection.

3. Enter the upload bandwidths provided by your ISP.

4. (Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.

5. (Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.

6. Save the settings.

display: !window['INCLUDE_VOIP'] && $.DEVICE_CONFIG.supportQosDownBW

type: step

1. Enable <b>QoS</b>.

2. Choose the <b>Line Type</b> of your router’s internet connection.

3. Enter the upload bandwidths provided by your ISP.

4. (Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.

5. (Optional) Enable <b>VoIP QoS</b>, VoIP packets will be transferred in high priority.

6. (Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.

7. Save the settings.

display: window['INCLUDE_VOIP'] && $.DEVICE_CONFIG.supportQosDownBW

type: step

1. Enable <b>QoS</b>.

2. Choose the <b>Line Type</b> of your router’s internet connection.

3. Enter the upload bandwidth provided by your ISP.

4. (Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.

5. (Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.

6. Save the settings.

display: !window['INCLUDE_VOIP'] && !$.DEVICE_CONFIG.supportQosDownBW

type: step

1. Enable <b>QoS</b>.

2. Choose the <b>Line Type</b> of your router’s internet connection.

3. Enter the upload bandwidth provided by your ISP.

4. (Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.

5. (Optional) Enable <b>VoIP QoS</b>, VoIP packets will be transferred in high priority.

6. (Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.

7. Save the settings.

display: window['INCLUDE_VOIP'] && !$.DEVICE_CONFIG.supportQosDownBW

type: step

To set up QoS for a specific device

type: title

1. In the <b>QoS Rule List</b> table, choose a priority section and click <b>Add</b>.

2. In the QoS Rule window, click View Existing Devices and choose a device, then click OK to add it to the rule.

type: step

Now, traffic from the specified device will be granted the corresponding priority.

type: paragraph

## lanAP · LAN

Help key: lanAP

#### MAC Address

The unique physical address of the router.

type: name

#### Address Type

The way to configure the AP's IP address. You can configure it manually(Static IP) or automatically(Smart DHCP). The IP parameters cannot be configured if you chosen Smart DHCP.

type: name

#### LAN IP

Keeps the AP's default IP address (192.168.0.254) or enter a new one. This IP address can be used to log in to the AP's web management page.

type: name

#### Subnet Mask

Select an assigned identifier used by the LAN port to route Internal and External traffic from the drop-down list or enter a new subnet mask format. The default value is 255.255.255.0.

type: name

## ledSchedule · LED Control

Help key: ledSchedule

Select Current LED Brightness.

display: window['INCLUDE_LED_BRIGHTNESS']

section: s_brightness_settings

type: paragraph

Once Night Mode is enabled, the LEDs will be off during the specified period everyday without affecting the router's performance.

type: paragraph

#### To enable Night Mode

1. Select Enable.

2. Specify a time period when the LEDs will be off.

3. Click Save.

type: step

## log · System Log

Help key: log

The System Log displays the most recent activities of the router. The table consists of the type, level and log content of the system logs which can be filtered to be viewed. You can also save the system logs to the local computer or send them to a remote server.

type: paragraph

#### To save system logs to the local computer

1. Set the Type and minimum level to filter the desired system logs. The Level list is in descending order, with the lowest level listed last.

2. Click Save Log to save the system logs file to the local computer.

type: step

## logCenter · Basic Log

Help key: logCenter

Basic Log is collected by default. You can view the general log of your device during operation in the table.

type: paragraph

Advanced Log

type: title

If you encounter a problem with your device that needs to be fixed, you can enable the Advanced Log collection feature to collect more detailed logs to help solve the problem.

type: paragraph

#### To use Advanced Log

1. Turn on the Enable switch. Since some logs may contain personal information (such as device name, MAC, IP, etc., but do not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can close it later here, and the permission will be revoked).

2. Set the Collect Time Schedule. You need to set the collection time manually. After setting, you can see the start and end time of collection in the following section. When the end time is reached, the device will automatically stop the Advanced Log collection.

3. Click Start to begin Log collection. You can stop the Log collection at any time after you have started it, you can also choose restart to restart the collection (the collected logs will be cleared) or click Update Now to update the Log collection status.

4. Click Download to download the collected logs. When a collected log exists, you can download the log through the Download button.

type: step

Collection Type configuration

type: title2

You can define the collection policy for each type of log in the Log Collection Type, and if you are not sure if you need to adjust it or how to configure it, keep the default configuration.

type: paragraph

#### System Log

1. Stored on the Local Device by default, if there are too many logs, the old logs will be overwritten.

type: paragraph

2. If you choose External Storage, log stores the backup to an external device or server, and you can keep all logs.

type: paragraph

The system will collect System Log by default. You can configure the log collection level and log storage location here.

type: name

#### Runtime Log

1. Stored on the Local Device by default, if there are too many logs, the old logs will be overwritten.

type: paragraph

2. If you choose External Storage, log stores the backup to an external device or server, and you can keep all logs.

type: paragraph

When enabled, the system will periodically collect runtime information. You can manually specify the collection period.

type: name

Remote Server Configuration

type: title2

You can optionally configure a remote file server to save logs.

type: paragraph

Upload

type: title2

Configure the server information used to upload the Log file. The Log will be uploaded as a file to the file server you specify after each generation.

type: paragraph

1. Set the URL of the Remote Server.

2. Set a file path on the Remote Server to save logs.

3.  Set up TLS for secure transfers.

type: step

Logging

type: title2

Configure the server information used to transfer System Log. The server side should support RFC5424 protocol. When enabled, System Log will be streamed to the server continuously.

type: paragraph

1. Choose a log level to upload all logs at that severity level and above.

2. Enter the IP address and port for the remote log server.

3. Set a timeout period after which log uploads will automatically stop.

type: step

## logConf · Log Settings

Help key: logConf

This feature allows you to cache the system logs to the router's local memory or send the system logs to a remote server.

display: !('INCLUDE_WE_REMOVE_LOG_CONTROL' in window && INCLUDE_WE_REMOVE_LOG_CONTROL)

type: paragraph

#### To cache the system logs to the router's local memory

1. Select Save Locally.

2. Select the minimum level of system logs to be saved from the drop-down list. The list is in descending order, with the lowest level listed last.

3. Click Save.

display: !('INCLUDE_WE_REMOVE_LOG_CONTROL' in window && INCLUDE_WE_REMOVE_LOG_CONTROL)

type: step

#### To send the system log to a remote server

1. Select Save Remotely. If the remote server has a log viewer client or a sniffer tool implemented, you can view and analyze the system log remotely in real-time.

2. Select the minimum level of system logs to be saved from the drop-down list. The list is in descending order, with the lowest level listed last.

3. Specify the IP address of the remote system log server in the Server IP field.

4. Specify the port number of the remote system log server in the Server Port field.

5. Select the local facility name of the remote server from the drop-down list.

6. Click Save.

type: step

## lteSmsDraftbox · Drafts

Help key: lteSmsDraftbox

This box displays all unsent messages. You can click the <b>Edit</b> button to edit the message and send it out.<br><br>Click <b>Refresh</b> to refresh the draft box.<br>Click <b>Delete</b> to delete the message(s) you select.

type: paragraph

## lteSmsInbox · Inbox

Help key: lteSmsInbox

This box displays the messages you have received.<br><br>Click <b>Refresh</b> to refresh the inbox.<br>Click <b>Delete</b> to delete the message(s) you select.

type: paragraph

## lteSmsNewMsg · New Message

Help key: lteSmsNewMsg

Enter the receiver's phone number in the <b>Phone Number</b> field and enter your message in the <b>Content</b> field. Click <b>Send</b> to send out your message.

type: paragraph

## lteSmsOutbox · Outbox

Help key: lteSmsOutbox

This box displays the messages you have successfully sent.<br><br>Click <b>Refresh</b> to refresh the outbox.<br>Click <b>Delete</b> to delete the message(s) you select.

type: paragraph

## lteSmsSettings · SMS Settings

Help key: lteSmsSettings

SMS Settings allows you to configure the <b>Message Center</b>. When <b>Message Center</b> is enabled, you can change the <b>Message Center Number</b>, which is the phone number that messages will be sent via. It is recommended not to change it because a wrong message center number will affect the SMS function of the router.

type: paragraph

## lteUssd · USSD

Help key: lteUssd

Unstructured Supplementary Service Data (USSD) is a technology that allows you to communicate with your service provider using short codes. It usually consists of a number that starts with * and ends with #. You can query various services on this page.

type: paragraph

#### To query service data

1. Enter the USSD request supported by the carrier and click <b>Send</b>.

2. You will see the message returned from the carrier in the <b>USSD Result</b> box.

type: step

## macFilter · MAC Filter Settings

Help key: macFilter

#### Restrict WiFi access (WiFi MAC Filtering)

Toggle On to control WiFi access using the MAC address of individual devices.

section: s_mac_filter_settings

type: name

Filtering Rules

section: s_filtering_rules

type: title

#### Block wireless access from the devices in the list below.

Select to block WiFi access from the devices in the list below.

section: s_filtering_rules

type: name

#### Allow WiFi access only from the devices in the list below.

Select to allow WiFi access only from the devices in the list below.

section: s_filtering_rules

type: name

Devices List

section: s_devices_list

type: title

#### MAC Address/Description

Displays the MAC address and description of the device.

section: s_devices_list

type: name

#### Enable

Click the Bulb icon to enable or disable the MAC filtering of the device.

section: s_devices_list

type: name

#### Modify

Displays options to Modify or Delete the corresponding entry.

section: s_devices_list

type: name

#### To add a new device

1. Click Add.

2. Enter the MAC address of the device.

3. Enter a description of the device.

4. Click Enable this entry.

5. Click OK.

section: s_devices_list

type: step

Devices Online

section: s_devices_online

type: title

#### Device Name

Displays the name of the connected device.

section: s_devices_online

type: name

#### IP Address

Displays the IP address of the connected device.

section: s_devices_online

type: name

#### MAC Address

Displays the MAC address of the connected device.

section: s_devices_online

type: name

#### Connection Type

Displays the connection type of the connected device, either wired or WiFi wireless.

section: s_devices_online

type: name

<strong>To block one or multiple devices</strong><br>In the Devices Online table, select the devices that you wish to block, click Block above the table. The selected devices will be automatically added to the Devices in Deny List.

section: s_devices_online

type: paragraph

## manageCtrl · Administration

Help key: manageCtrl

Administration allows you to manage the login password and the access permission of the connected clients to the router.

type: paragraph

Account Management

display: clientLocal === 1

section: s_account_management

type: title

This feature allows you to change your login password.

display: clientLocal === 1

section: s_account_management

type: paragraph

#### To change the password

1. Enter Old Password.

2. Enter New Password.

3. Confirm New Password.

4. Click Save.

display: clientLocal === 1

section: s_account_management

type: step

Session Timeout

display: window['INCLUDE_WEB_SESSION_CONFIG']

type: title

This feature allows you to manage the session timeout for web.

display: window['INCLUDE_WEB_SESSION_CONFIG']

type: paragraph

User Account Permission Settings

display: $.userType == 'Admin'

section: s_user_permission_settings

type: title

Decide which settings are visible/editable/remotely accessible on the router’s web page for your customers.

display: $.userType == 'Admin'

section: s_user_permission_settings

type: paragraph

Aginet Config

display: ($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG)

section: s_aginet_config

type: title

Save current settings as default settings.

display: ($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG)

section: s_aginet_config

type: paragraph

Decide whether to disable the superadmin account after saving Aginet Config settings.

display: ($.userType == 'Admin' && INCLUDE_USER_RESTRICTION && INCLUDE_WEB_AGILECONFIG)

section: s_superadmin_config

type: paragraph

Decide whether to disable restore all default settings to Vendor default value through telnet.

display: ($.userType == 'Admin' && INCLUDE_AGC_DIS_TELNETFULLRESET && INCLUDE_WEB_AGILECONFIG)

section: s_telnet_fullreset

type: paragraph

Enable Save Easymesh Topology Information, the device’s role and mesh information will be saved as the default settings. After being reset, the device will retain its role as a controller and agents will automatically reconnect to the device.

display: ($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG && INCLUDE_EASYMESH_RESET_SAVE_MESH_ROLE)

section: s_headDisableResetSaveMesh

type: paragraph

Local Management

section: s_local_management

type: title

This feature allows local devices to access and manage the router. By default, all local devices can access and manage the router via HTTP.

section: s_local_management

type: paragraph

#### To change the local management settings

1. Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.

2. Keep the Port for HTTP and Port for HTTPS as the default settings.

3. If you only want to allow one specific device to manage the router, enter the IP Address or MAC Address of the device in the IP/MAC Address field.

4. Click Save.

5. Now you can manage the router via HTTP (http://tplinkmodem.net) or/and HTTPS (https://tplinkmodem.net).

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

section: s_local_management

type: step

#### To change the local management settings

1. Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.

2. Keep the Port for HTTP and Port for HTTPS as the default settings.

3. If you only want to allow one specific device to manage the router, enter the IP Address or MAC Address of the device in the IP/MAC Address field.

4. Click Save.

5. Now you can manage the router via HTTP (http://tplinkmodem.net) or/and HTTPS (https://tplinkmodem.net).

display: !(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

section: s_local_management

type: step

Note If a warning pops up when you visit https//tplinkmodem.net, click Trust (or a similar option) to continue.

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

section: s_local_management

type: paragraph

Note If a warning pops up when you visit https//tplinkmodem.net, click Trust (or a similar option) to continue.

display: !(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

section: s_local_management

type: paragraph

Remote Management

display: $.routerMode != 'AP'

section: s_remote_management

type: title

The Remote Management feature allows remote devices to access and manage the router. By default, all remote devices cannot access and manage the router.

display: $.routerMode != 'AP'

section: s_remote_management

type: paragraph

#### To set up Remote Management

1. Enable Remote Management if you want to allow Remote Management via HTTPS, or enable Remote Management and then disable Remote Management via HTTPS if you want to allow Remote Management via HTTP.

2. Keep the Port as the default setting.

###### Only the Following IP Addresses

Enter the IP Address of the remote device to access the router.

display: $.routerMode != 'AP'

section: s_remote_management

type: name

###### All

All remote devices can access the router.

display: $.routerMode != 'AP'

section: s_remote_management

type: name

Select to decide which remote device can access the router remotely

display: $.routerMode != 'AP'

section: s_remote_management

type: paragraph

4. Click Save.

5. Now you can remotely manage the router via the address displayed under Manage This Router via the Address.

display: $.routerMode != 'AP'

section: s_remote_management

type: step

Note If a warning pops up when you visit the above address remotely, click Trust (or a similar option) to continue.

display: $.routerMode != 'AP'

section: s_remote_management

type: paragraph

Http Referer Head Check

section: s_referer_head_check

type: title

This feature protects network against CSRF attacks. Select this option to enable or disable the HTTP Referer Header Check.

section: s_referer_head_check

type: paragraph

Certificate

section: s_certificate

type: title

A file that provides you with authentication information. Download and install the certificate for Local/Remote Management via HTTPS if you need it. Once the certificate is installed, warnings will not pop up when you access the router via HTTPS.

section: s_certificate

type: paragraph

Note For the comprehensive guide, please refer to the User Guide on the product's support page.

section: s_certificate

type: paragraph

ICMP Ping

section: s_icmp_ping

type: title

ICMP (Internet Control Message Protocol) Ping is used to diagnose the network by sending ICMP echo request packets to the target remote or local host and waiting for an ICMP response.

section: s_icmp_ping

type: paragraph

#### Remote

Select if you want the computers on a public network to ping the router's WAN IP address.

display: $.routerMode != 'AP'

section: s_icmp_ping

type: name

#### Local

Select if you want the computers on a private network to ping the router's LAN IP address.

section: s_icmp_ping

type: name

Session ID

display: INCLUDE_PADT_PRECEDE

section: s_session_id

type: title

When Session ID function is enabled, it will be saved into Flash every time the PPP connection is updated. This can prevent some problems of PPPoE/L2TP/PPTP connection being rejected to reconnect to servers when the device is powered off or the network disconnect accidentally.

display: INCLUDE_PADT_PRECEDE

section: s_session_id

type: paragraph

## more · More Features

Help key: more

Download the Tether app and subscribe to enjoy the full features of HomeShield.

type: paragraph

## multiSSID · Multi-SSID

Help key: multiSSID

#### 2.4GHz | 5GHz

Click the corresponding button to enable the 2.4GHz or 5GHz Multi-SSID Network.

display: INCLUDE_WIFI_6G != 1

type: name

#### 2.4GHz | 5GHz | 6GHz

Click the corresponding button to enable the 2.4GHz, 5GHz or 6GHz Multi-SSID Network.

display: INCLUDE_WIFI_6G == 1

type: name

#### Enable

Click the corresponding button to enable the Multi-SSID.

type: name

#### Network Name (SSID)

Either use the default SSID or create a new name using 1 to 32 characters. This field is case-sensitive.

type: name

#### Hide SSID

Select this checkbox if you want to hide the Multi-SSID.

type: name

#### Security

##### WiFi Security off

Select this option to disable the WiFi Encryption. This is not recommended.

type: name

##### WPA/WPA2/WPA3-Personal

###### Version

Select a security version. WPA3-SAE is more secure. However, please make sure your WiFi device support WPA3-SAE before enabling it. If you are not sure, please select Auto.

type: name

###### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

type: name

###### Password

Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

type: name

###### Password

###### 1

The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

###### 2

The password should not have consecutive identical characters and should not be the same as Network Name (SSID).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Enter a password that meets the following requirements:

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Select this option to enable the wireless security. This is highly recommended to protect the Multi-SSID Network from unauthorized access. If selected, configure the following.

type: name

Select one of the following security options

type: name

#### Allow guests to see each other

Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with each other via methods such as Network Neighborhood and Ping.

type: name

#### Allow guests to access my local network

Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with the devices connected to your router’s LAN ports or main network via methods such as Network Neighborhood and Ping.

display: INCLUDE_EASYMESH_TS == 0

type: name

#### Use the Following DNS Addresses

If your ISP provides a specific (fixed) DNS IP address for Multi-SSID, enable "Use the Following DNS Addresses" and enter the address(es) in the DNS Server field. Otherwise, disable this feature to obtain the DNS IP address(es) assigned by the server automatically.

display: INCLUDE_WIFI_MSSID_DNS_SETTING == 1

type: name

#### Wireless Schedule

With Multi SSID Schedule, you can disable the Multi SSID wireless signal during a specific period. For example, you can turn off the Multi SSID wireless signal between 00:00 am and 07:00 am.<br><br> <strong>Note</strong><br> This function will enable the Multi SSID first.

display: INCLUDE_WIFI_MSSID_SCHEDULE == 1

type: name

## multiSSIDBasic · Multi-SSID

Help key: multiSSIDBasic

#### 2.4GHz | 5GHz

Click the corresponding button to enable the 2.4GHz or 5GHz Multi-SSID Network.

display: INCLUDE_WIFI_6G != 1

type: name

#### 2.4GHz | 5GHz | 6GHz

Click the corresponding button to enable the 2.4GHz, 5GHz or 6GHz Multi-SSID Network.

display: INCLUDE_WIFI_6G == 1

type: name

#### Enable

Click the corresponding button to enable the Multi-SSID.

type: name

#### Network Name (SSID)

Either use the default SSID or create a new name using 1 to 32 characters. This field is case-sensitive.

type: name

#### Hide SSID

Select this checkbox if you want to hide the Multi-SSID.

type: name

#### Allow guests to access my local network

Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with the devices connected to your router’s LAN ports or main network via methods such as Network Neighborhood and Ping.

display: INCLUDE_EASYMESH_TS == 0

type: name

## multipleNat · Multiple NAT

Help key: multipleNat

Multi-NAT can be used where you have been allocated multiple public IP addresses by your ISP. Instead of a many-to-one relationship, you can have a one-to-one relationship between a public IP address and an internal/private IP address.

display: INCLUDE_MULTIPLE_NAT

type: paragraph

#### NAT Mode

##### Server

Configure a specific WAN IP. All the LAN packets will pass through the WAN by this IP setting.

display: INCLUDE_MULTIPLE_NAT

type: name

##### One-One

Configure a specific LAN IP to correspond to a specific WAN IP. Packets of the specific LAN IP will pass through the WAN by this specific WAN IP setting.

display: INCLUDE_MULTIPLE_NAT

type: name

##### Many-One

Configure a segment of LAN IPs to correspond to a specific WAN IP. Packets of this segment of LAN IPs will pass through the WAN by this specific WAN IP setting.

display: INCLUDE_MULTIPLE_NAT

type: name

##### Many-Many

Configure the specific segment of LAN IPs to correspond to the specific segment of WAN IPs. Packets of  this segment of LAN IPs will pass through the WAN by this specific WAN IP setting. The specified WAN IPs can be less than LAN IPs. The Many-Many profile will work as several Many-One profiles each of which binds several LAN IPs with one WAN IP.

display: INCLUDE_MULTIPLE_NAT

type: name

display: INCLUDE_MULTIPLE_NAT

type: name

#### To create a NAT

1. Click <b>Add</b> to create a profile for a NAT.

2. Choose a NAT mode: Server/One-One/Many-One/Many-Many.

3. Set the basic information for the profile.（Refer to <b>NAT Mode</b> for details.）

4. Click <b>Enable</b> and click the <b>Save</b> button to save the profile.

display: INCLUDE_MULTIPLE_NAT

type: step

## networkCheck · Network Check

Help key: networkCheck

Network Security

type: title2

#### Wi-Fi Password

To enhance the Wi-Fi security, set a password using a mix of digits, letters and symbols.

type: name

#### Guest Network

Guest network provides your guests with a separate network without disclosing your main network, thus protecting your home network security. However, it is recommended to use a strong password or disable Guest Network when not needed to avoid being hacked.

type: name

#### Firmware Update

A new firmware is released to improve user experience by fixing bugs, enhancing stability or adding new features. It is recommended to update the firmware to the latest version.

type: name

#### Remote Management

Remote Management allows you to access the web management page of the router from the internet, which may bring security risks. It is recommended to disable this feature when not needed. To disable it, go to the Administration page of the web management page of the router.

type: name

#### Respond to Pings from WAN

It is recommended to disable this feature to ignore ping packets from the WAN, thus protecting your network from potential attacks.

type: name

#### DMZ, Port Triggering, Virtual Servers

DMZ, Port Triggering, and Virtual Servers allow access to the local devices and servers from the internet, which may bring security risks. It is recommended to disable these features when not needed. To disable these features, go to the NAT Forwarding page of the web management page of the router.

type: name

## networkMap · Network Map

Help key: networkMap

In Network Map, you can view the current network connection status and wireless information of the router and the information of connected devices.

type: paragraph

Internet

type: title

Displays the Internet information.

type: paragraph

Speed Test

display: INCLUDE_SPEEDTEST && !$.hideSpeedtest

type: title

This feature tests the current upload and download speeds you're getting from your service provider and provides helpful advice about your internet's capabilities.

display: INCLUDE_SPEEDTEST && !$.hideSpeedtest

type: paragraph

Tip For a more accurate result, try closing down other apps and programs.

display: INCLUDE_SPEEDTEST && !$.hideSpeedtest

type: paragraph

History - A record of previous speed tests.

display: INCLUDE_SPEEDTEST && !$.hideSpeedtest

type: paragraph

Test Again - Click to perform a speed test.

display: INCLUDE_SPEEDTEST && !$.hideSpeedtest

type: paragraph

Main AP

type: title

Displays the current network information of the wireless networks and the LAN ports.

type: paragraph

Mesh Devices

display: INCLUDE_ONEMESH

type: title

#### Name

Displays the name of the mesh device connected to the router.

display: INCLUDE_ONEMESH

type: name

#### Model

Displays the product model of the mesh device.

display: INCLUDE_ONEMESH

type: name

#### Status

Displays the connection status of the mesh device.

display: INCLUDE_ONEMESH

type: name

#### Location

Displays the location of the mesh device.

display: INCLUDE_ONEMESH

type: name

You can click <span class="table-grid-icon edit-modify-icon"></span> to modify the device information.

display: INCLUDE_ONEMESH

type: paragraph

MLO

display: INCLUDE_WIFI_MLO && INCLUDE_WISP_DE

type: title

With MLO, WiFi 7 supports establishing multiple links between the Station (STA, such as your phone) and WiFi access point (AP, such as your router). For clients supporting MLO, enable MLO can increase throughput, reduce latency, and improve reliability.

display: INCLUDE_WIFI_MLO && INCLUDE_WISP_DE

type: paragraph

Mesh Devices

display: window['INCLUDE_WISP_DE']

type: title

Displays the mesh devices connected to the router.

display: window['INCLUDE_WISP_DE']

type: paragraph

Clients

type: title

Displays the network name (editable), assigned IP address and MAC address of the connected clients of the router.

type: paragraph

Phone

display: INCLUDE_VOIP

type: title

Displays the device name and phone numbers that are in use.

type: paragraph

#### Number for Incoming Calls

Displays the numbers used by your telephony devices to receive incoming calls through your router.

display: INCLUDE_VOIP

type: name

#### Internal Number

Displays phone numbers that are used to make calls between telephony devices connected to the same router. It is preset and could not be changed.

display: INCLUDE_VOIP

type: name

#### Number for Outgoing Calls

Displays the numbers used by your telephony devices to make outgoing calls through your router. The default is Auto, which means the router will select an available number to be the outgoing number which can be changed on the VoIP page.

display: INCLUDE_VOIP

type: name

Call Log

display: window['INCLUDE_WISP_DE']

type: title

Call Log records the details of incoming calls and outgoing calls through your router. Toggle On to enable Call Log.

display: window['INCLUDE_WISP_DE']

type: paragraph

Voice Mail List

display: window['INCLUDE_WISP_DE']

type: title

This table displays details of all recorded voice mails.

display: window['INCLUDE_WISP_DE']

type: paragraph

USB Disk

display: INCLUDE_USB_STORAGE

type: title

Displays relevant information of USB disk connected to the router via USB port.

display: INCLUDE_USB

type: paragraph

USB Printer

display: INCLUDE_USB_OVER_IP

type: title

Displays the name of the printer connected to the router via USB port.

display: INCLUDE_USB

type: paragraph

## openvpnServer · OpenVPN

Help key: openvpnServer

With OpenVPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.

section: s_openvpn

type: paragraph

#### Service Type

Select the communication protocol for the OpenVPN server UDP or TCP.

section: s_openvpn

type: name

#### Service Port

Enter a communication port number between 1024 and 65535. The default and common service port is 1194.

section: s_openvpn

type: name

#### VPN Subnet/Netmask

Enter the range of IP addresses that can be leased to the clients by the OpenVPN server.

section: s_openvpn

type: name

#### Client Access

##### Home Network Only

Client can only access the home network. The client's default route will not be changed.

section: s_openvpn

type: name

##### Internet and Home Network

Client can access the home network, and Internet sites or services with a geographic limitation when you are out of the country. The client's default route will be altered.

section: s_openvpn

type: name

Select the access type for the OpenVPN client.

section: s_openvpn

type: name

Certificate

section: s_certificate

type: title

Use the certificate for the information and identity of VPN connection for remote clients.<br />Click Generate to generate a new certificate.

section: s_certificate

type: paragraph

Configuration File

section: s_configuration_file

type: title

Remote clients will use the configuration file to access the router.<br />Click Export to save the OpenVPN configuration file.

section: s_configuration_file

type: paragraph

VPN Client Installation Guide

type: title

Before you configure the OpenVPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for WAN port. And make sure the external port of NAT settings is not the service port, and the System Time is synchronized with Internet.

type: paragraph

#### To connect the client devices to the OpenVPN server

1. Select Enable VPN Server.

2. Configure the OpenVPN server parameters (Service Type, Service Port, Client Access and VPN Subnet/Netmask) and click Save.

3. Click Export to save the configuration file.

4. On the client devices, download and install the OpenVPN client utility from the website openvpn.net.The official supported platforms include Windows, Mac OSX, and Linux.

5. Launch the OpenVPN client utility and add a new VPN connection using the saved configuration file to connect the client device to the VPN server.

type: step

Note To learn more about OpenVPN clients, visit the website openvpn.net.

type: paragraph

## operateMode · Operation Mode

Help key: operateMode

#### Router

In this mode, your router connects to the Internet directly via Dynamic IP, Static IP, PPPoE, L2TP or PPTP and shares the Internet access to multiple wired or wireless devices. NAT, firewall and DHCP server are enabled by default. Select this mode if you are a first-time user or you are not currently using any other routers.

type: name

#### Access Point

In this mode, your router connects to a wired or wireless router via an Ethernet cable and extends the wireless coverage of your existing network. Functions like NAT, Parental Controls and QoS are not supported in this mode. The IP address of this router is assigned by the root router's DHCP Server. If you don't know the IP address of this router, you can use http//tplinkmodem.net to log in to the web management page.

type: name

#### Range Extender

In this mode, your router connects to a  wireless router  and extends the wireless coverage of your existing network. Functions like NAT, Parental Controls and QoS are not supported in this mode. The IP address of this router is assigned by the root router's DHCP Server. If you don't know the IP address of this router, you can use http//tplinkmodem.net to log in to the web management page.

display: INCLUDE_RE_MODE && !(INCLUDE_EASYMESH && $.easymeshEnable == '1')

type: name

## packetCapture · Packet Capture

Help key: packetCapture

This feature can capture the packets of the WAN interface and save the captured packets on the device or upload to the remote server.

section: s_packet_capture_settings

type: paragraph

#### To use Packet Capture

1. Enable Packet Capture Since some data packets may contain personal information (such as MAC, IP, etc., but will not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can later close it here, and the permission will be revoked).

2. Set password of your root account.If you're using default login password, please change it.

3. Set a Timeout duration after which Packet Capture will disable automatically.

4. Set the maximum file size of captured packets according to Maximum memory usage.

5. Select a WAN port to capture network packets.

6. Set the direction of network packets.

7. Set the filename of the capture file.

8. Select the storage path of the capture file.

9. Start capture.

section: s_packet_capture_settings

type: step

Packet Capture History

section: s_packet_capture_history

type: title

This table displays the history of capture and you can delete/upload/download the capture file.

section: s_packet_capture_history

type: paragraph

Remote File Server

section: s_packet_capture_upload

type: title

Settings of remote server, if you need to upload the capture file, please set your remote server URL,transaction protocol,username and password.

section: s_packet_capture_upload

type: paragraph

## parentCtrl · Parental Controls

Help key: parentCtrl

With Parental Controls, you can block inappropriate, explicit and malicious websites; restrict access by certain times of day (for example, Facebook or YouTube during homework time).

section: s_parental_controls

type: paragraph

Devices Under Parental Controls

section: s_devices_under_parental_control

type: title

This table displays the information and settings of the devices that are currently restricted by Parental Controls.

section: s_devices_under_parental_control

type: paragraph

#### To restrict a new client device

1. Toggle On Parental Controls.

2. Click Add.

3. Click Scan to choose a currently connected device from the Access Devices List; or enter the Device Name and MAC Address manually to add a device that is not connected.

4. Click the Effective Time icon to specify a time period during which the restriction applies.

5. Enter a brief description into the Description field.

6. Select Enable This Entry.

7. Click Save.

section: s_devices_under_parental_control

type: step

Note If you want to disable this entry, click the Bulb icon.

section: s_devices_under_parental_control

type: paragraph

Content Restriction

section: s_content_restriction

type: title

Content Restriction allows you to restrict access to specific websites using keywords and domain names. The client devices being controlled by Parental Controls can or cannot access these websites depending on the restriction policy you select.

section: s_content_restriction

type: paragraph

#### To specify the content to access

1. Toggle On Content Restriction.

2. Select the Restriction Policy according to the needs:<br>A. If you want the controlled devices to have access to all websites except certain ones, select Deny List.<br>B. If you want the controlled devices to only have access to certain websites, select Allow List.

3. Click Add a New Keyword to add a web address keyword (for example, wikipedia) or domain name to the Deny List or to the Allow List.

4. Click Save.

section: s_content_restriction

type: step

## parentCtrl_hs · Parental Controls

Help key: parentCtrl_hs

Age

type: title

We will preset the parental controls rules based on the age range. You can always change it in profile settings.

type: paragraph

Categories

type: title

Select the categories of web content you want to block profiles from accessing.

type: paragraph

1. Mature Content: Sites that contain violent, illicit, and adult content.

2. Gaming: Sites that provide or give access to web-hosted or downloadable games, including online gaming, game console, and browser games.

3. Streaming & Media: Sites that offer audio and/or video content, including music & audio, TV & video, home video/DVD, MP3/MIDI, and movies.

4. Chat and Messaging: Sites that provide communication services, including email, chatting, and messaging.

5. Online Shopping: Sites that offer online shopping services.

6. Social: Sites that distribute personal expression or communication, linking people and their personal activities including social networking and dating/personals.

7. File Sharing: Sites that provide or give access to file sharing and distribution, such as peer-to-peer sharing.

type: step

## parentCtrl_v2 · Parental Controls

Help key: parentCtrl_v2

Parental Controls allows you to set up unique restrictions on internet access for each member of your family. You can block inappropriate content, set daily limits for the total time spent online and restrict internet access to certain times of the day.

section: s_parental_controls

type: paragraph

To create a profile for internet access restrictions

section: s_parental_controls

type: title

1. Click <b>Add</b> to create a profile for a family member.

##### Set the basic information for the profile.

1. Name the profile.

2. Click <b>Add</b> and specify the devices belonging to the family member.

3. Click <b>Next</b>.

section: s_parental_controls

type: step

##### Specify the filter content for this profile.

1. Select a filter level based on the age of the family member. Blocked content will then be displayed in the <b>Filter Content</b> list.

2. (Optional) Delete items from the <b>Filter Content</b> list, add items from the <b>Available Categories</b> list, or click <b>Add a New Keyword</b> to add a filter keyword (for example, "Facebook") or URL.

3. Click <b>Next</b>.

section: s_parental_controls

type: step

##### Set time restrictions on internet access.

1. Enable <b>Time Limits</b> for <b>Mon to Fri</b> and <b>Sat & Sun</b>, then set the daily internet time allowed.

2. Enable <b>BedTime</b> on <b>School Nights</b> (Sunday to Thursday) and <b>Weekend</b> (Friday and Saturday), then set the time period during devices in the profile cannot access the internet.

3. Click <b>Save</b>.

section: s_parental_controls

type: step

section: s_parental_controls

type: step

To monitor internet usage of a family member

section: s_parental_controls

type: title

1. Find the profile of the family member, then click the <b>Insights</b> icon.

2. On the <b>Top 5 Visits</b> page, select a day of the last 7 days to check the time spent online and top visited websites. You can block the websites if needed.

3. On the <b>Blocked History</b> page, select a day of the last 7 days to check the blocked website history. You can unblock websites if needed, and click <b>Unblocked Websites</b> to view them.

section: s_parental_controls

type: step

To pause or resume internet access of a family member

section: s_parental_controls

type: title

Find the profile of the family member, then click the <b>Pause</b>/<b>Play</b> icon.

section: s_parental_controls

type: paragraph

## plmnLock · SIM Card Restriction

Help key: plmnLock

You need to use a SIM card supported by your ISP for cellular surfing, if you need to remove this restriction, please contact your ISP to get an unlock code.

type: paragraph

## portFiltering · Service Filtering

Help key: portFiltering

With Service Filtering, you can prevent certain users from accessing the specified service, even block Internet access completely.

type: paragraph

Filtering List

type: title

This table displays the details of all the filtering rules.

type: paragraph

#### To add a filtering rule

1. Toggle On Service Filtering.

2. Click Add.

3. Select a service type from the drop-down list and the following four fields will be auto-populated. Select Custom when your desired service type is not listed, and enter the information manually.

4. Specify the IP address(es) that this filtering rule will apply to.

5. Click Save.

type: step

Note If you want to disable this entry, click the Bulb icon.

type: paragraph

## portMirror · Port Mirror

Help key: portMirror

This feature copies network packets of the WAN port to a specific LAN port for data analysis and network monitoring.

type: paragraph

#### To use Port Mirroring

1. Enable Port Mirroring.

2. Enter your password for current login account as key (this feature will only be enabled after verification).

3. Select a LAN port to mirror network packets of the WAN port.

4. Set a Timeout duration after which Port Mirroring will disable automatically. If you set Timeout to 0 seconds, Port Mirroring will not disable automatically.

5. Save the settings.

display: INCLUDE_PORT_MIRROR_WITHOUT_AUTH != 1

type: step

#### To use Port Mirroring

1. Enable Port Mirroring.

2. Select a LAN port to mirror network packets of the WAN port.

3. Set a Timeout duration after which Port Mirroring will disable automatically. If you set Timeout to 0 seconds, Port Mirroring will not disable automatically.

4. Save the settings.

display: INCLUDE_PORT_MIRROR_WITHOUT_AUTH == 1

type: step

## portTrigger · Port Triggering

Help key: portTrigger

Port Triggering is used to forward traffic on a certain port to specific server on the network.

type: paragraph

The table displays the relevant parameters of the port triggering.

type: paragraph

#### Application

Displays the name of the application.

type: name

#### Trigger Port

Displays the outgoing traffic port used to trigger a filtering rule of an outgoing connection.

type: name

#### Triggering Protocol

Displays the protocol used for Triggering Port. TCP, UDP, or All (All protocols supported by the router).

type: name

#### External Port

Displays the port or port range used by the remote system. A response using one of these ports will be forwarded to the PC which triggers this rule. You can input at most 5 groups of ports (or port sections). Every group of ports must be separated with "," (commas), for example, 2000-2038, 2046, 2050-2051, 2085, 3010-3030.

type: name

#### External Protocol

Displays the protocol used for Incoming Port TCP, UDP, or ALL (all protocols supported by the router).

type: name

<strong>Note</strong><br>Each rule can only be used by one host at a time.

type: paragraph

#### To set up a Port Triggering rule

1. Click Add.

2. Select an interface name from the drop-down list.

3. Click View Existing Applications to select an application from the list to automatically populate the default values into the appropriate fields. If you want to add an unlisted application, manually enter the Application, Triggering Port, Triggering Protocol, External Port and External Protocol.

4. Select Enable This Entry.

5. Click Save.

type: step

<strong>Note</strong><br>If you want to disable this rule, click the Bulb icon.

type: paragraph

## pptpvpnServer · PPTP VPN

Help key: pptpvpnServer

With PPTP VPN, you can use the Internet to easily and rapidly access the network when you are out of home. It may be prevented by some ISP. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.

type: paragraph

#### Client IP Address

Enter the range of IP addresses (up to 10 clients) that can be leased to the clients by the PPTP VPN server.

type: name

#### Username and Password

Enter the username and password to authenticate clients to the PPTP VPN server.

type: name

VPN Client Installation Guide

type: title

Before you configure the PPTP VPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for the WAN port. Please make sure the external port of NAT settings is not 1723 and the System Time is synchronized with Internet.

type: paragraph

#### To connect the client devices to the PPTP VPN server

1. Select Enable VPN Server.

2. Configure the PPTP VPN server parameters and click Save.

3. On the client devices, create a PPTP VPN connection. The official supported platforms include Windows, Mac OSX, Linux, iOS, and Android.

4. Launch the PPTP VPN program, add a new connection and enter the domain name of the registered DDNS service or the static IP address that is assigned to the WAN port, to connect the client device to the PPTP VPN server.

type: step

## printSrv · Printer Server

Help key: printSrv

#### Printer Server

Toggle On to enable the printer server function.

type: name

#### Printer Name

Displays the name of the printer connected to the router.

type: name

## pushService · Push Service

Help key: pushService

With this feature, you can have e-mail sent to you informing you of the latest events that you are interested in, such as missed calls or voice mails.

type: paragraph

#### To configure Push Service

1. Toggle On <b>Push Notification via E-mail.</b>

2. Select the event(s) you want to be informed of, Missed Calls or/and Voice Mails, and click Save.

E-mail Address - Specify the e-mail address from which the push notification is sent.

type: paragraph

Username - Enter the username of the e-mail account, usually the same as the e-mail address.

type: paragraph

E-mail Password - Enter the e-mail password for authentication.

type: paragraph

SMTP Server Address - Enter the SMTP server address of your e-mail account. Consult your e-mail service provider if you are not sure about the SMTP settings.

type: paragraph

SMTP Server Port - Enter the port number of the SMTP server. By default, SMTP uses port 25 which also supports STARTTLS, a command to encrypt connections. If you want to secure the communication between the sender and the receiver, use SMTP connections secured by SSL/TLS, default to port 465; or use SMTP connections secured by STARTTLS, default to port 587.

type: paragraph

SSL - Enable this feature if the SMTP server requires a secure connection.

type: paragraph

STARTTLS - This feature upgrades an existing insecure connection to a secure connection using SSL/TLS. Make sure the SMTP server supports STARTTLS before enabling this feature, or Push Service will not work.

type: paragraph

Test - Click to test the connection to the SMTP server. If the test fails, you should double-check your sender account settings.

type: paragraph

Configure the Sender Account Settings

type: paragraph

4. Enter the receiver e-mail address. It can be the same as the sender e-mail address.

5. Click Save.

type: step

## qos · Quality of Service (QoS)

Help key: qos

This feature helps the router allocate upstream bandwidth to improve the network’s overall performance.

type: paragraph

#### To set up QoS:

1. Enable <b>Upstream QoS</b>.

2. Enter your total upstream bandwidth.

###### PQ (Priority Queueing)

Select this if you want to ensure services in higher-priority queues. The router will process outgoing traffic from the highest-priority queue first, then from a lower-priority queue.

display: INCLUDE_HW_QOS_ECONET

type: name

###### WRR (Weighted Round Robin)

Select this if you want to balance traffic in queues proportional to their queue weight. The router will process more packets in a queue if the queue has a higher weight.

display: INCLUDE_HW_QOS_ECONET

type: name

Select the scheduling strategy according to your needs:

type: paragraph

4. Save the settings.

type: step

## qosApp · Flow Classification

Help key: qosApp

This feature allows you to add classification rules to choose certain kinds of applications to enter a specific queue. You need to configure queues on the <b>Queue Settings</b> page first.

type: paragraph

#### To add a classification rule

1. Click <b>Add</b>.

2. Specify a class name and keep the entry enabled.

3. Select the applications to enter a queue.

4. Select the direction of application traffic.

5. Select a queue from the list of queues you configured on the <b>Queue Settings</b> page.

6. Select the DSCP value to mark packets of the specified applications.

7. Select the 802.1P priority to mark packets of the specified applications.

8. (Optional) If you want to limit the rate and traffic amount of the applications, enable <b>Policer</b>, and set the maximum rate and burst traffic amount.

9. Click <b>OK</b> to add the rule.

type: step

## qosClsEdit · Flow Classification

Help key: qosClsEdit

This page allows you to add classification rules to choose certain kind of packages to enter a queue. The classification of packages is based mainly on the differences of data link layer header, network layer header, transport layer header and so on.An option should be empty if you don't want to use it for a classification.

type: paragraph

Flow Classification List

type: title

#### Class Name

Each classification has a unique name as its identification.

type: name

#### Order

Each packet can match only one flow classification. Matching is started from low order to high order.

type: name

#### Ingress interface

Classification will only take effect at packets ingressing from this interface.

type: name

#### Ether Type

Ethernet protocol for classification.

type: name

#### Source MAC Address

Source mac address for classification.

type: name

#### Source MAC Mask

Source mac mask for classification.

type: name

#### Destination MAC Address

Destination mac address for classification. Please note that only LAN mac address can take effect.

type: name

#### Destination MAC Mask

Destination mac mask for classification.

type: name

#### Source IP Address

Source ip address for classification.

type: name

#### Source IP Mask

Source ip mask for classification.

type: name

#### Destination IP Address

Destination ip address for classification.

type: name

#### Destination IP Mask

Destination ip mask for classification.

type: name

#### DSCP Check

Classification will only take effect at packets having this DSCP.

type: name

#### Protocol

Classification will only take effect at packets of this protocol.

type: name

#### Engress Interface

Classification will only take effect at packets engressing to this interface.

type: name

#### Queue

Packets matching the classification will enter this queue.

type: name

#### Mark DSCP

Packets matching the classification will be marked at DSCP field.

type: name

#### Mark 802.1P Priority

Packets matching the classification will be marked at 802.1P field.

type: name

#### Committed Rate

Set the maximum rate allowed for the flow.

type: name

#### Committed Burst Size

Set the maximum traffic amount allowed to be transmitted in case of a burst of traffic.

type: name

#### To add a new classification

1. Click Add.

2. Enter a classification name.

3. Select Order.

4. Select ingress interface.

5. Select ethernet type. (optional)

6. Enter source MAC address. (optional)

7. Enter source MAC address mask. (optional)

8. Enter destination MAC address. (optional)

9. Enter destination MAC address mask. (optional)

10. Config extra settings about the ethernet type. (optional)

11. Select a queue into which packets enter.

12. Select DSCP mark value. (optional)

13. Select 802.1P mark value. (optional)

14. Select Enable this entry.

15. Click OK to save Classification.

type: step

#### To delete a classification

1. In the classification list, select the corresponding checkbox of the rules to be deleted and click Delete above the table to delete selected classifications, or click Delete icon to delete one classification.

type: step

## qosDatabase · Database Upgrade

Help key: qosDatabase

We will release the latest database version on www.tp-link.com. You can download and update the router's database to extend its supported applications.

type: paragraph

#### New Database File

Click Browse to locate the latest database file. Select it and click Upgrade to upgrade the database to the latest version.

type: name

## qosList · Queue Settings

Help key: qosList

This page allows you to manage your network with queues. With SP algorithm, you can define packets which is more important and get throught more quickly; with WRR algorithm, you can allocate quota of bandwith to certain kind of packets.

type: paragraph

Queue List

type: title

#### Queue Name

Each queue has a unique name as its identification.

type: name

#### Interface

Choose the interface this queue will manage.

type: name

#### Shaping

allocate upstream bandwidth

type: name

#### Scheduling Algorithm

SP or WRR algorithm. When Interface is DSL, SP and WRR both exists, but SP is prior to WRR. 

type: name

#### Precedence

Queue's packet get through network more quickly with higher precedence.Value of 1 is highest.It is only valid when algorithm is SP.

type: name

#### Weight (%)

It is the queue's Quota bandwidth, caculated as persentage of the total bandwidth. It is only valid when algorithm is WRR.

type: name

#### To add a new queue

1. Click Add.

2. Enter a queue name.

3. Select interface.

4. Enter queue's Shaping rate.

5. Select queue's precedence if queue's algorithm is SP.

6. Enter queue's weight if queue's algorithm is WRR.

7. Click OK to save queue.

type: step

#### To delete a queue

1. In the queue list, select the corresponding checkbox of the queue to be deleted and click Delete above the table to delete multi queues, or click delete icon to delete one queue.

type: step

#### Enable Force Weight

['This item is available only when scheduling algorithm is WRR. Enable this if you want to force reserving bandwidth for the queue according to the specified weight regardless of its traffic amount.']

type: name

## qosSettings · QoS

Help key: qosSettings

The QoS (Quality of Service) helps to prioritize the Internet traffic based on the needs. You can specify the priority level for a device or an application in the QoS Rules List.

type: paragraph

#### Line Type

Select the correct line type of your broadband connection.

type: name

#### Max Upstream/Downstream Rate

Displays the max upstream/downstream rate of packets transmitted through the WAN port in theory.

type: name

#### Upload Bandwidth

Enter the maximum upload bandwidth provided by the ISP.

type: name

#### Download Bandwidth

Enter the maximum download bandwidth provided by the ISP.

type: name

#### IPTV QoS

The IPTV QoS helps to prioritize the IPTV traffic based on the IPTV Priority and the percentage of the corresponding priority configured in the Advanced section. By default, the IPTV Priority is high.

display: INCLUDE_IPTV==1

type: name

#### IPTV Priority

Specify the priority level for IPTV traffic.

display: INCLUDE_IPTV==1

type: name

#### VoIP QoS

The VoIP QoS helps to distribute specific bandwidth to the VoIP traffic. The distributed bandwidth varies depending on the model and software version of the router.

display: INCLUDE_VOIP==1

type: name

#### Advanced

##### High/Middle/Low Priority

Specify a percentage for the high/middle/low priority traffic.

type: name

Note <br>1. The maximum amount (percentage) of all priorities is 100%.<br>2. The percentage of the high/middle/low priority must meet the following requirement high > middle > low.

type: paragraph

type: name

QoS Rule List

type: title

Here you can add detailed QoS rules to proritize the Internet traffic.

type: paragraph

#### To set up a QoS rule

1. Click Add.

2. Select a priority type to add the QoS rule.<br>By Device - Click Scan to select the desired device, or manually enter a device name and its MAC address.<br>By Application - Select the desired application or customize an application by configuring the name, protocol and destination port (1-65535).  You can enter a single port or a port range (e.g. 21 or 36-105).

3. Click Save.

type: step

Note You can drag a rule among different priority lists to change its priority.

type: paragraph

## qosShape · Shaping Group

Help key: qosShape

This page allows you to set Shaping Group rules including the Max Upstream and the Max Downstream, and choose whether to enable the rules. In Advance->QoS->Classification, you can apply the Shaping Group rules that have been set.

type: paragraph

## qosShapeList · Classification

Help key: qosShapeList

This page allows you to limit the user’s upload or download actions based on the Shaping Group rules that have been set. You can select the user to be limited by SSID, MAC, or IP. You can add filter rules and limitation rules in Flow Classification.

type: paragraph

Note: To make QoS work properly, the limitation mode added in Flow Classification need to be the same as that of Shape Mode.

type: paragraph

To add a new flow classification:

type: title

#### Click Add.

type: step

#### Create the Class name.

type: step

#### Select the limitation mode (SSID, IP, or MAC).

type: step

#### Configure the detailed parameters of limitation rules.

1. SSID: Select the Wi-Fi to be limited.

2. IP: Select the IP address to be limited.

3. MAC: Select the MAC address to be limited.

type: step

#### Add Shaping Group rules that have been set in Advance->QoS->Shaping Group.

type: step

#### Click OK to save.

type: step

## restart · Reboot

Help key: restart

The Reboot feature cleans the cache to enhance the running performance of the router. You can reboot the router manually or set it to reboot regularly.

type: paragraph

To reboot manually

type: title

Click Reboot and wait a few minutes for the router to restart.

type: paragraph

To reboot automatically

type: title

1. Enable Reboot Schedule.

2. Specify the Time when the router reboots and the Repeat Interval to decide how often it reboots.

3. Click Save.

type: step

## restartSchedule · System Reboot

Help key: restartSchedule

System rebooting helps clean the router’s cache to enhance its running performance. Click <b>Reboot</b> to restart the router immediately.

section: s_reboot

type: paragraph

Reboot Schedule

section: s_reboot_schedule

type: title

1. Enable Reboot Schedule.

2. Specify the Reboot Time when the router reboots and the Repeat Interval to decide how often it reboots.

3. Click Save.

section: s_reboot_schedule

type: step

## rip · RIP Settings

Help key: rip

#### MD5 Authentication

Enable MD5 Authentication to enhance the rip RA packets security.

type: name

#### MD5 Key ID 0

Setting the MD5 Key ID 0 value.

type: name

#### MD5 Key ID 1

Setting the MD5 Key ID 1 value.

type: name

#### Interface

the WAN interface name of the RIP rule table's entry used in.

type: name

#### Version

the RIP version (RIPv1/RIPv2) of the RIP rule table's entry used.

type: name

#### AcceptRA

Enable it to make the RIP rule entry can accept the Router Advertisement.

type: name

#### SendRA

Enable it to make the RIP rule entry can send the Router Advertisement.

type: name

#### Enabled

Enable it to make the RIP rule entry active for IPv4.

type: name

#### RipngEnabled

Enable it to make the RIP rule entry active for IPv6, which is also known as Ripng.

type: name

#### Modify

Click here to modify the RIP rule entry.

type: name

## route · Static Routing

Help key: route

Static Routing is used to predetermine a fixed route for the network information packets to reach a specific host or network.

type: paragraph

#### To set up a static routing

1. Click <b>Add</b>.

2. Enter an IP address in the Network Destination field to assign the static route for this entry.

3. Enter a subnet mask in the Subnet Mask field to determine the network portion and host portion of the IP address.

4. Enter a gateway IP address in the Gateway field to connect the router to the network or host.

5. Select <b>LAN</b> or a <b>WAN</b> interface in the Interface field to specify the type of the Network Destination.

6. Select <b>Enable This Entry</b>.

7. Click <b>Save</b>.

type: step

Note If you want to disable this entry, click the Bulb icon.

type: paragraph

## routeList · Routing Table

Help key: routeList

This page displays the system routing table

type: paragraph

## sectionSettings · Section Settings

Help key: sectionSettings

This page allows you to set the permission to access each function page for users with different roles.

type: paragraph

#### To add a new section setting:

1. Click Add.

2. In Page Name, search the function page to be limited.

3. If the function page selected in step 2 is divided into smaller sections, you can choose the sections at Section Name for more detailed management. If the selected function page doesn’t have smaller a section, only one option All will show in Section Name, which is unselectable.

4. In Role, select the user (User, Remote, or Admin) to whom you want to apply the new section setting.

5. In Limit, select the limitation mode. Visibility means the user can’t view the corresponding function page. Editability means the user can view the corresponding function page, but can’t edit it. Limitability is for the section chosen in step 3, which means the user can’t view the corresponding section.

6. Click OK to save.

type: step

## sessionTimeout · Session Timeout Settings

Help key: sessionTimeout

This page allows you to set the session timeout for system connection.

type: paragraph

#### Enable Session Timeout Settings

Toggle On to enable Session Timeout Settings feature.

type: name

#### TCP Session Timeout

After the specified time, if the established TCP connection is not active, the connection will be cleared. The default value is 432000 seconds.

type: name

#### UDP Session Timeout

After the specified time, if the UDP connection does not respond, the connection will be cleared. The default value is 30 seconds.

type: name

#### UDP Stream Timeout

After the specified time, for the established UDP streams, the connections will be cleared. The default value is 180 seconds.

type: name

## sfpWan · Internet Setup

Help key: sfpWan

You can set up an Internet connection and modify settings in the existing connection on this page.

type: paragraph

<br><br>Select the Internet Connection Type and enter the corresponding parameters.

type: paragraph

#### VLAN ID

Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.

type: name

#### Priority (0-7)

Enter the priority value provided by your internet service provider.

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

type: name

#### Multicast VLAN (1 - 4094)

Enter the multicast VLAN ID provided by your internet service provider.

display: (INCLUDE_ADSLWAN || INCLUDE_PON_GPON)

type: name

Advanced Internet Config

type: title

You can enable PPPoE Internet, and set the PPPoE username prefix and suffix.

type: paragraph

#### Enable PPPoE Internet Domain

When enabled, you can set the PPPoE username prefix and suffix.

type: name

#### PPPoE Username Prefix

You can set the PPPoE username prefix.

type: name

#### PPPoE Username Suffix

You can set the PPPoE username suffix.

type: name

WAN Lock

display: $.userType == 'Admin'

type: title

When enabled, you can specify the IP range that is allowed to access the internet. If the IP obtained after the WAN dial-up is within the range, the connection can access the internet. If it is not within the range, the connection will be disabled.

display: $.userType == 'Admin'

type: paragraph

Default Gateway

display: INCLUDE_DEFAULT_GATEWAY == 1

type: title

Set the mode of default gateway for IPv4 and IPv6

display: INCLUDE_DEFAULT_GATEWAY == 1

type: paragraph

#### Default Gateway

Auto The device automatically selects the prior connection (such as Ewan and MBB , MBB is prior).

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### WAN Priority

Created WAN connection entry name Specify a created Internet type connection as the default route.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### DNS lookup

Set the DNS lookup domain name for networking detection.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### IPv4 Ping

Set the IPv4 address of networking detection Ping.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

#### IPv6 Ping

Set the IPv6 address of networking detection Ping.

display: INCLUDE_DEFAULT_GATEWAY == 1

type: name

Internet Connection Type Dynamic IP

type: title

Select this type if you are provided with a DHCP server connection by the ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Default Gateway

These parameters are automatically assigned by the DHCP server from the ISP.

type: name

#### Renew

Click to get new IP parameters from the DHCP server.

display: INCLUDE_ETHERNET_MULTI_WAN == 0

type: name

#### Release

Click to release all IP addresses assigned by the DHCP server.

display: INCLUDE_ETHERNET_MULTI_WAN == 0

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Default Gateway

These parameters are automatically assigned by the DHCPv6 server from the ISP.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Get IP Using Unicast DHCP

Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.

type: name

##### Use the Following DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

##### Host Name

Enter a value into this field to specify the host name of the router.

type: name

type: name

Internet Connection Type Static IP

type: title

Select this type if you are provided with a specific (fixed) IP address, subnet mask, default gateway, and DNS parameters by your ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Default Gateway/Primary DNS/Secondary DNS

Enter the information provided by your ISP.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Default Gateway/Primary DNS/Secondary DNS

Enter the information provided by your ISP.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type PPPoE

type: title

Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.

type: paragraph

#### Enable Internet Domain

Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername

type: name

#### Username/Password/Confirm Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

type: name

#### Secondary Connection (Dynamic IP or Static IP)

##### Dynamic IP

Select this if the IP address and Subnet Mask are assigned automatically by your ISP.

type: name

##### Static IP

Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.

type: name

type: name

#### Connection Mode

##### Auto

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

type: name

##### On Demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

type: name

##### Manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

type: name

#### Authentication Type

##### Auto

If Auto (default), the router automatically determines the authentication type used by the ISP.

type: name

##### PAP

If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.

type: name

##### CHAP

If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.

type: name

##### MS-CHAP

If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.

type: name

Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.

type: name

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### Service Name/Access Concentrator Name

By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.

type: name

##### MTU Size

<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.

type: paragraph

The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use the IP Specified by ISP

If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.

type: name

##### Echo Request Interval

Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.

type: name

##### Use the Following DNS Addresses

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use the IPv6 Addresses Specified by ISP

If the ISP provides the specific (fixed) IPv6 addresses, enable Use the IPv6 Addresses Specified by ISP and enter the addresses into the ISP Specified IPv6 Address and ISP Specified IPv6 Gateway fields.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type Bridge

type: title

Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.

type: paragraph

Internet Connection Type L2TP/PPTP

display: INCLUDE_PPTP || INCLUDE_L2TP

type: title

#### L2TP/PPTP

Select this type if you connect to an L2TP/PPTP VPN Server and are provided with a username, password, and IP Address/Domain Name of the server by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### IP Address/Primary DNS

These parameters will be automatically assigned by the DHCP server from your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Secondary Connection (Dynamic IP or Static IP)

##### Dynamic IP

Select this if the IP address and Subnet Mask are assigned automatically by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Static IP

Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### VPN Server IP/Domain Name

Enter the VPN server's IP address or domain name provided by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is 1460 Bytes(1420 for PPTP). Do not change the default MTU size unless required by your ISP.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

#### Connection Mode

##### Always On

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Connect on demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

##### Connect manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button.This mode also supports the Max Idle Time function. Enter a Max Idle Time (in minutes) to specify the maximum time the Internet connection can be inactive before it is terminated. The default value is 15 minutes. If you want the Internet connection remains active at all time, enter 0 (zero).

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

display: INCLUDE_PPTP || INCLUDE_L2TP

type: name

MAC Clone

type: title

Select the appropriate MAC Clone method as you need.

type: paragraph

#### Do NOT Clone MAC Address

Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.

type: name

#### Clone Current Computer MAC Address

Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.

type: name

#### Use Custom MAC Address

Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.

type: name

Interface Binding

type: title

Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.

type: paragraph

## smarthomeDU · Deployment Unit

Help key: smarthomeDU

On this page, you can install the applications.

type: paragraph

#### To install an application:

1. Click Add.

2. Enter an URL that links to the application.

3. Enter the container’s UUID (Universally Unique Identifier).

4. If the URL requires a username and password to download applications, you need to enter them. If the URL doesn’t require a username or password, leave them blank.

5. Click OK to save.

type: step

## smarthomeEE · TPEE

Help key: smarthomeEE

This page allows you turn on/off the TPEE function.TPEE allows user to download and install the applications.

type: paragraph

## smarthomeEU · Execution Unit

Help key: smarthomeEU

This page allows you to start or stop the applications.

type: paragraph

## snmp · SNMP Settings

Help key: snmp

SNMP (Simple Network Management Protocol) allows management applications to retrieve status updates and statistics from the SNMP agent within this device.

type: paragraph

#### SNMP Agent/SNMP Agent for WAN

Toggle On to enable the built-in SNMP agent that allows the router to operate as the operational role in receiving and processing of SNMP messages, sending responses to the SNMP manager, and triggering SNMP traps when an event occurs.

type: name

#### Read-only Community

Displays the default public community string that protects the router from unauthorized access.

type: name

#### Write Community

Displays the default read and write community string that protects the router from unauthorized changes.

type: name

#### System Name

Displays the administratively-assigned name for this managed device.

type: name

#### System Description

Displays the textual description of the managed device.  This value should include the full name and version identification of the system's hardware type, software operating-system, and networking software.

type: name

#### System Location

Displays the physical location of this device (e.g. telephone closet, 3rd floor).

type: name

#### System Contact

Displays the textual identification of the contact person for this managed device, together with information on how to contact this person.

type: name

#### Trap Manager IP

Displays the IP address of the host to receive the traps.

type: name

## softup · Firmware Upgrade

Help key: softup

Firmware Upgrade updates the router's firmware with new features and/or bug fixes. It's recommended that you upgrade the router with the latest firmware file to ensure optimal performance.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

type: paragraph

<b>Noticing the following will help you avoid an upgrade failure</b>

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

type: paragraph

#### Before upgrading

1. Make sure that you have a stable connection between the router and the computer. It's NOT recommended that you upgrade the firmware wirelessly.

2. Make sure that you have removed all USB devices connected to the router.

3. Remember to back up the router's configuration file.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

type: step

#### While upgrading

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

type: step

Keep the router POWERED ON until the upgrade completes.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

type: paragraph

To auto update firmware online

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_online_autoup

type: title

#### Auto Update allows your router to automatically update to the latest firmware that provides better network performance.

1. Make sure your router is set to <b>Get from the Internet</b> in <b>Time Settings</b>.

2. Enable <b>Auto Update</b> and set the update time period.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_online_autoup

type: step

To upgrade the firmware online

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_online_upgrad

type: title

Click <b>Check for Upgrades</b>. If a new firmware is displayed, click <b>Upgrade</b> and click <b>Yes</b> when prompted, then the router will automatically download the latest firmware file and upgrade.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_online_upgrad

type: paragraph

To upgrade the firmware manually

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_local_upgrade

type: title

1. Click <b>Support</b> at the bottom of the page and download the latest firmware to the computer. Please make sure that the firmware file you are going to download matches with the router's hardware version as shown on the page.

2. Click <b>Browse</b> and select the downloaded firmware file.

3. Click <b>Upgrade</b>.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_local_upgrade

type: step

The firmware upgrade takes a few minutes to complete. The router will automatically reboot when the firmware upgrade is finished.

display: 'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1

section: s_local_upgrade

type: paragraph

Before upgrading the firmware of the router,you will need to download the latest firmware update from the <a href='http://www.tp-link.com/en/download'>TP-Link Download Center page</a> to your computer.

display: !('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)

section: s_local_upgrade

type: paragraph

#### <b>IMPORTANT</b> To prevent upgrade failure, please note the following

1. Make sure the latest firmware file is matched with the hardware version (as shown under the <b>Firmware Upgrade</b> page).

2. Make sure that you have a stable connection between the router and your computer. It is <b>NOT</b> recommended to upgrade the firmware wirelessly.

3. Make sure you have remove all the USB storage devices connected to the router before the firmware upgrade to prevent data loss.

4. Back up your router configuration.

5. Do not turn off the Router during the firmware upgrade.

display: !('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)

section: s_local_upgrade

type: step

#### To upgrade the router's firmware

1. Click <b>Browse</b>.

2. Locate and select the downloaded firmware file.

3. Click <b>Upgrade</b>.

display: !('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)

section: s_local_upgrade

type: step

## stat · Traffic Statistics

Help key: stat

#### Enable Traffic Statistics

Toggle On to enable Traffic Statistics feature.

section: s_traffic_statistics

type: name

#### Statistics Interval

Update statistics at every set interval.

section: s_traffic_statistics

type: name

Traffic Statistics List

section: s_traffic_statistics_list

type: title

#### IP/MAC Address

The IP and MAC addresses of the connected clients.

section: s_traffic_statistics_list

type: name

#### Total Packets

The total number of packets received and transmitted by the router.

section: s_traffic_statistics_list

type: name

#### Total Bytes

The total number of bytes received and transmitted by the router.

section: s_traffic_statistics_list

type: name

#### Current Packets

The total number of packets received and transmitted at a specific time interval in seconds.

section: s_traffic_statistics_list

type: name

#### Current Bytes

The total number of bytes received and transmitted at a specific time interval in seconds.

section: s_traffic_statistics_list

type: name

#### Current ICMP Tx

Displays the current transmission rate of the ICMP packets transmitted through the WAN port over the maximum transmission rate per second.

section: s_traffic_statistics_list

type: name

#### Current UDP Tx

Displays the current transmission rate of the UDP packets transmitted through the WAN port over the maximum transmission rate per second.

section: s_traffic_statistics_list

type: name

#### Current SYN Tx

Displays the current transmission rate of the TCP SYN packets transmitted through the WAN port over the maximum transmission rate per second.

section: s_traffic_statistics_list

type: name

#### Modify

Click the <b>Trash</b> icon to delete the corresponding statistics.

section: s_traffic_statistics_list

type: name

#### Refresh

Click to update the statistic information on the page.

section: s_traffic_statistics_list

type: name

#### Reset

Click to reset all statistic values in the list to zero.

section: s_traffic_statistics_list

type: name

#### Delete All

Click to delete all statistic information in the list.

section: s_traffic_statistics_list

type: name

## status · Status

Help key: status

You can see the basic informations on this page.

type: paragraph

Mobile

display: INCLUDE_LTEWAN == 1

type: title

#### Mobile Service Provider

The name of the Mobile Service Provider.

display: INCLUDE_LTEWAN == 1

type: name

#### Network Type

The current network type of the internet service.

display: INCLUDE_LTEWAN == 1

type: name

#### Band

Wireless band

display: INCLUDE_LTEWAN == 1

type: name

#### Data

The total data used. If <b>Data Limit</b> is enabled, the total data allowance and the data left will be displayed here.

display: INCLUDE_LTEWAN == 1

type: name

#### Upload Speed

The current upload speed.

display: INCLUDE_LTEWAN == 1

type: name

#### Download Speed

The current download speed.

display: INCLUDE_LTEWAN == 1

type: name

#### SIM Card Status

The current status of the SIM card.

display: INCLUDE_LTEWAN == 1

type: name

#### Signal Strength

The current signal strength of the network.

display: INCLUDE_LTEWAN == 1

type: name

#### RSRP

The current RSRP (Reference Signals Received Power) value. It is a measurement of the received power level in an LTE cell network.

display: INCLUDE_LTEWAN == 1

type: name

#### RSRQ

The current RSRQ (Reference Signal Receiving Quality) value. It is a measurement of the received quality.

display: INCLUDE_LTEWAN == 1

type: name

#### SNR

The current SNR (Signal to Noise Ratio) value. It is a measure that compares the level of a desired signal to the level of background noise.

display: INCLUDE_LTEWAN == 1

type: name

#### MCC

Mobile Country Code. Indicates the home country of the SIM card or current network.

display: INCLUDE_LTEWAN == 1

type: name

#### MNC

Mobile Network Code. Indicates the home region of the SIM card or current network.

display: INCLUDE_LTEWAN == 1

type: name

#### IMSI

International Mobile Subscriber Identity. An IMSI is a number that identifies a cellphone plan subscriber. Usually stored on SIM card.

display: INCLUDE_LTEWAN == 1

type: name

#### ICCID

Integrated Circuit Card ID , a globally unique serial number that identifies the SIM card. a 19- or 20-digit number that’s typically printed on the back of a SIM card.

display: INCLUDE_LTEWAN == 1

type: name

#### MSISDN

Mobile Station Integrated Services Digital Network. It is the phone number which identifies a device during calls or data sessions.

display: INCLUDE_LTEWAN == 1

type: name

#### Cell ID

Cell Identifier, the Cell ID of the current cell.

display: INCLUDE_LTEWAN == 1

type: name

#### PCI

Physical Cell Identifier, PCI of the current cell.

display: INCLUDE_LTEWAN == 1

type: name

#### TAC

Tracking Area Code, the TAC of the current cell.

display: INCLUDE_LTEWAN == 1

type: name

#### UL MCS

Uplink MCS(Modulation and Coding Scheme)，higher MCS means higher transmission efficiency, which is related to network signal quality.

display: INCLUDE_LTEWAN == 1

type: name

#### DL MCS

Downlink MCS(Modulation and Coding Scheme)，higher MCS means higher transmission efficiency, which is related to network signal quality.

display: INCLUDE_LTEWAN == 1

type: name

#### Uplink Bandwidth

The bandwidth which is used for transmission of signals from the device to the base station.

display: INCLUDE_LTEWAN == 1

type: name

#### Downlink Bandwidth

The bandwidth which is used for transmission of signals from the base station to the device.

display: INCLUDE_LTEWAN == 1

type: name

#### Uplink Frequency

The frequency which is used for transmission of signals from the device to the base station.

display: INCLUDE_LTEWAN == 1

type: name

#### Downlink Frequency

The frequency which is used for transmission of signals from the base station to the device.

display: INCLUDE_LTEWAN == 1

type: name

#### PUCCH TXP:

Transmission Power of the PUCCH (Physical Uplink Control Channel). It is a measurement of the transmission power of the device.

display: INCLUDE_LTEWAN == 1

type: name

#### E-ARFCN

E-UTRA ARFCN(Absolute Radio Frequency Channel Number).

display: INCLUDE_LTEWAN == 1

type: name

#### SS-RSRP

SS reference signal received power. It is a measurement of the received power level in a NR cell network.

display: INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1

type: name

#### SS-RSRQ

SS reference signal received quality. It is a measurement of the received quality in a NR cell network.

display: INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1

type: name

#### SS-SINR

SS Signal to Interference and Noise Ratio.

display: INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1

type: name

#### NR-ARFCN

5G NR ARFCN(Absolute Radio Frequency Channel Number).

display: INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1

type: name

Internet

type: title

Displays relevant information about the Internet connection.

type: paragraph

#### IPv4 | IPv6

Select either IPv4 or IPv6 to display the corresponding parameters.

type: name

WiFi

type: title

Displays relevant information about the wireless network.

type: paragraph

#### 2.4GHz | 5GHz

Select either 2.4GHz or 5GHz to display the corresponding parameters.

display: INCLUDE_WIFI_6G != 1

type: name

#### 2.4GHz | 5GHz | 6GHz

Select either 2.4GHz, 5GHz or 6GHz to display the corresponding parameters.

display: INCLUDE_WIFI_6G == 1

type: name

#### MLO

Select MLO to display the corresponding parameters.

display: INCLUDE_WIFI_MLO == 1

type: name

LAN

type: title

Displays information about the Ethernet (LAN) ports.

type: paragraph

#### IPv4 | IPv6

Select either IPv4 or IPv6 to display the corresponding parameters.

type: name

Multi-SSID

display: INCLUDE_CPU_MEMORY_DISPLAY == 0

type: title

Displays relevant information about the multi-ssid WiFi network.

display: INCLUDE_CPU_MEMORY_DISPLAY == 0

type: paragraph

#### 2.4GHz | 5GHz

Select either 2.4GHz or 5GHz to display the corresponding parameters.

display: INCLUDE_CPU_MEMORY_DISPLAY == 0

type: name

Performance

display: INCLUDE_CPU_MEMORY_DISPLAY == 1

type: title

Displays usage about CPU and memory in percentage.

display: INCLUDE_CPU_MEMORY_DISPLAY == 1

type: paragraph

DSL

display: $.sysMode == 'DSL'

type: title

Displays information about the DSL connection.

display: $.sysMode == 'DSL'

type: paragraph

PON

display: $.sysMode == 'PON'

type: title

Displays information about the PON connection.

display: $.sysMode == 'PON'

type: paragraph

## sysMode · Operation Mode

Help key: sysMode

Select the router's operation mode according to your network environment.

type: paragraph

#### DSL Modem Router Mode

Enables multi-users to share Internet via xDSL using its xDSL port and share it wirelessly over the crystal clear 5GHz band and the 2.4GHz band.

type: name

#### 3G/4G Router Mode

Enables multi-users to share a 3G or 4G Internet connection using a compatible SIM card.

display: INCLUDE_USB_3G_DONGLE

type: name

#### Wireless Router Mode

Enables multi-users to share Internet via Ethernet WAN (EWAN) using its interchangeable LAN4/WAN port and share it wirelessly over the crystal clear 5GHz band and the 2.4GHz band.

type: name

## time · Time Settings

Help key: time

Time Settings allows you to configure the system time and Daylight Saving Time for the router. Once the system time is modified, it will be applied to time-based functions and configurations such as Parental Controls.

display: WEB_INCLUDE_DST

section: s_system_time

type: paragraph

Time Settings allows you to configure the system time for the router. Once the system time is modified, it will be applied to time-based functions and configurations such as Parental Controls.

display: !WEB_INCLUDE_DST

section: s_system_time

type: paragraph

System Time

section: s_system_time

type: title

Selected by default, Get from the Internet allows you to get the system time from the Internet.

section: s_system_time

type: paragraph

#### To get time from the Internet

1. Select the local Time Zone from the drop-down menu.

2. In the NTP Server I field, enter the IP address or domain name of the desired NTP Server. (Optional)

3. In the NTP Server II field, enter the IP address or domain name of the second NTP Server. (Optional)

4. Click Get from the Internet.

5. Click Save.

section: s_system_time

type: step

Get from PC allows you to get the system time from the PC. Please confirm the PC time before configuration.

section: s_system_time

type: paragraph

#### To get time from PC

1. Select Get from PC and Click Save.

section: s_system_time

type: step

If the device cannot automatically obtain time from the Internet or PC, you can manually configure the system time.

section: s_system_time

type: paragraph

#### To manually set time

1. Enter your local date in MM/DD/YY into the Date field.

2. Choose your local time from the drop-down list (In 24-hour clock format, e.g. 16:00:00 is 04:00PM).

3. Click Save.

section: s_system_time

type: step

Daylight Saving Time

display: WEB_INCLUDE_DST

section: s_daylight_saving_time

type: title

This feature can automatically synchronize the system time with daylight saving time.

display: WEB_INCLUDE_DST

section: s_daylight_saving_time

type: paragraph

#### To set up Daylight Saving Time

1. Select Enable Daylight Saving Time.

2. Specify a time period of the daylight saving time in the local time zone.

3. Click Save.

display: WEB_INCLUDE_DST

section: s_daylight_saving_time

type: step

## tpee · TPEE

Help key: tpee

This page allows you turn on/off the TPEE function.TPEE allows user to download and install the applications.

type: paragraph

## tr369 · TR369 Settings

Help key: tr369

TR369, also known as User Services Platform (USP), allows USP Controller to remotely manage home network devices, performing software upgrades, automatic configuration, network diagnostics, etc. You may configure this function under your ISP's instructions.

section: s_tr369

type: paragraph

TR369 Configurations

section: s_tr369

type: title

There are two different TR369 Connection Types currently, which require different TR369 configuration parameters.

section: s_tr369

type: paragraph

MQTT

section: s_tr369

type: title

MQTT (Message Queuing Telemetry Transport) is a lightweight broker-based publish/subscribe messaging protocol, which provides real-time and reliable messaging services for connecting remote devices with minimal code and low bandwidth requirements.

section: s_tr369

type: paragraph

#### TR369 Connection Name

Enter the TR369 connection name to identify a TR369 configuration, which is a required and unique parameter.

section: s_tr369

type: name

#### MQTT Server Domain Name

Enter the IP address or domain name of the MQTT Server which is provided by your ISP.

section: s_tr369

type: name

#### MQTT Server Port

Enter the port to connect MQTT Server.

section: s_tr369

type: name

#### Username & Password

Enter the username and password for authenticating the MQTT client when connecting to the MQTT broker.

section: s_tr369

type: name

#### Agent Endpoint ID

Agent Endpoint ID is the unique USP identifier for this USP Agent, which is generated automatically and can not be modified.

section: s_tr369

type: name

#### Agent MQTT Topic

Enter the topic name the agent needs to be configured.

section: s_tr369

type: name

#### Controller Endpoint ID

Enter the unique USP identifier for this USP Controller.

section: s_tr369

type: name

#### Controller MQTT Topic

Enter the topic name the USP Controller has subscribed to.

section: s_tr369

type: name

WebSocket

section: s_tr369

type: title

WebSocket is a communication protocol designed to establish a persistent bidirectional communication channel between a client and a server.

section: s_tr369

type: paragraph

#### TR369 Connection Name

Enter the TR369 connection name to identify a TR369 configuration, which is a required and unique parameter.

section: s_tr369

type: name

#### Agent Endpoint ID

Agent Endpoint ID is the unique USP identifier for this USP Agent, which is generated automatically and can not be modified.

section: s_tr369

type: name

#### Agent Path

Enter the service path that is provided by the WebSocket Server in TR369 agent to exchange USP messages.

section: s_tr369

type: name

#### Agent Port

Enter the port number used by the WebSocket Server in TR369 agent to receive USP messages.

section: s_tr369

type: name

#### Agent Enable Encryption

When this button is enabled, encryption must be used for all connections to the WebSocket Server in TR369 agent.

section: s_tr369

type: name

#### Controller Endpoint ID

Enter the unique USP identifier for this USP Controller.

section: s_tr369

type: name

#### Controller Host

Enter the hostname or IP Address of the Controller’s WebSocket server.

section: s_tr369

type: name

#### Controller Path

Enter the service path that is provided by the Controller’s WebSocket server to exchange USP messages.

section: s_tr369

type: name

#### Controller Port

Enter the port number used by the Controller’s WebSocket server to receive USP messages.

section: s_tr369

type: name

#### Controller Enable Encryption

When this button is enabled, encryption must be used for this connection to Controller’s WebSocket Server.

section: s_tr369

type: name

Operate TR369 Settings

section: s_tr369

type: title

Operations are allowed in TR369 Settings.

section: s_tr369

type: paragraph

#### Add & Modify TR369 Configurations

Please add and modify TR369 Connections according to the configuration provided by your ISP.

section: s_tr369

type: name

#### Enable & Disable TR369 Connections

This is used to turn on and turn off a TR369 remote management connection.

section: s_tr369

type: name

#### Delete TR369 Configurations

Please delete the connection only if absolutely necessary.

section: s_tr369

type: name

## trafficCtrl · Bandwidth Control

Help key: trafficCtrl

Bandwidth Control allows you to configure the Upstream Bandwidth and Downstream Bandwidth of the network, and the combined throughput should not exceed 1000000 Kbps. For optimal bandwidth control, please select the correct Line Type and consult your ISP for the total allowed bandwidth for upstream and downstream.

section: s_bandwidth_control

type: paragraph

#### To configure Bandwidth Control

1. Enable Bandwidth Control.

2. Select the correct Line Type of your broadband connection.

3. Enter the total upload and download speed through the WAN port in the Total Upstream Bandwidth and Total Downstream Bandwidth field

###### Upstream Bandwidth Guarantee

Enter a value in Kbps to guarantee sufficient upload bandwidth for IPTV service.

display: INCLUDE_IPTV

section: s_bandwidth_control

type: name

###### Downstream Bandwidth Guarantee

Enter a value in Kbps to guarantee sufficient download bandwidth for IPTV service.

display: INCLUDE_IPTV

section: s_bandwidth_control

type: name

(Optional) Enable IPTV Bandwidth Guarantee.

display: INCLUDE_IPTV

section: s_bandwidth_control

type: paragraph

5. (Optional) Enable Telephony Bandwidth Guarantee to ensure sufficient bandwidth for Telephony service.

6. Click Save.

section: s_bandwidth_control

type: step

Controlling Rules

section: s_bandwidth_rules

type: title

This table displays details of all controlling rules.

section: s_bandwidth_rules

type: paragraph

#### To add a new rule

1. Click Add.

2. Enter a range of IP addresses to be controlled.

3. Enter a range of port numbers to be controlled.

4. Select the protocol type for this rule.

5. Select a priority level for this rule. 1 is the highest priority level and 8 is the lowest priority level. The total upload and download bandwidth will be allocated to guarantee the minimal rate of all bandwidth control rules.

6. Enter the minimum and maximum upload bandwidth (in Kbps) through the WAN port.

7. Enter the minimum and maximum download bandwidth (in Kbps) through the WAN port.

8. Select Enable This Entry.

9. Click Save.

section: s_bandwidth_rules

type: step

Note If you want to disable this entry, click the Bulb icon.

section: s_bandwidth_rules

type: paragraph

## udpxy · UDP Proxy

Help key: udpxy

UDP proxy receives and transforms specific multicast packets into unicast packets, and sends them to clients via TCP connections.

type: paragraph

## upnp · UPnP

Help key: upnp

By default, the UPnP (Universal Plug-and-Play) feature is enabled to allow devices, such as computers and Internet appliances, to automatically discover and communicate with each other on the local network.

section: s_upnp

type: paragraph

You may need to enable the UPnP if you want to use applications for multiplayer gaming, peer-to-peer connections, real-time communication (such as VoIP or teleVoIP conference) or remote assistance, etc.

section: s_upnp

type: paragraph

#### UPnP/UPnP Port Forwarding

1. When both are enabled, you can add automatic UPnP port forwarding rules for devices that are plugged into the LAN ports of the modem router, such as the IP camera and game console.

2. When UPnP or UPnP Port Forwarding is disabled, UPnP port forwarding rules cannot be added for these devices.

display: INCLUDE_UPNP_PORTMAP_SWITCH

section: s_upnp

type: step

#### UPnP Service List

The UPnP Service List displays the UPnP information of the local host(s).

section: s_upnp_service_list

type: name

## usb3g · 3G/4G Settings

Help key: usb3g

#### Enable 3G/4G as a backup solution for Internet access

Select the checkbox to enable 3G/4G as the backup solution for Internet access.

type: name

#### 3G/4G USB Modem

Displays whether or not a 3G/4G USB modem is plugged into the router.

type: name

#### PIN Status

Displays the PIN status of the SIM card, including Unable to unlock SIM card, Ready, SIM Locked, PIN Locked, and Unknown Error.

type: name

#### Mobile ISP

Displays the ISP (Internet Service Provider) of the 3G or 4G network. You can select your mobile ISP after you enable 3G/4G as the backup solution for Internet access.

type: name

#### Set Dial Number, APN, Username and Password manually

Select the checkbox to set the Dial Number, APN, Username and Password manually.

type: name

#### Dial Number/APN/Username/Password

Enter the Dial Number, APN, Username and Password provided by your ISP.

type: name

#### Authentication Type

Select an authentication type from the drop-down list. The default method is Auto. Some ISPs may require a specific authentication type, please confirm it with your ISP or keep the default settings.

type: name

#### Connection Status

Displays whether or not the router is connected to the 3G or 4G network.

type: name

The following settings will only display if you enable 3G/4G as the backup solution for Internet access.

type: paragraph

< Advanced >

type: paragraph

#### MTU Size (in bytes)

The typical MTU (Maximum Transmission Unit) size for 3G or 4G network is 1480 Bytes.

type: name

#### Echo Request Interval

Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.

type: name

#### Use the IP Specified by ISP

If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.

type: name

#### Use the Following DNS Addresses

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the DNS IP address(es) automatically.

type: name

#### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

#### 3G/4G USB Modem Settings

Click to configure the advanced settings of the 3G/4G USB modem by uploading the downloaded .bin file(s).

type: name

## usb3gModemList · 3G/4G USB Modem Settings

Help key: usb3gModemList

This table displays details of configured 3G/4G USB Modems.

type: paragraph

#### To upload 3G/4G USB modem configuration files

1. Click Add.

2. Click Browse. Locate and select the downloaded .bin files.

3. Click Upload.

type: step

## usbManage · USB Storage Device

Help key: usbManage

This feature allows you to share USB storage devices among different clients in the local area network or through the Internet.

type: paragraph

Device Settings

section: s_device_settings

type: title

The Device Settings section displays the basic information of the USB storage device connected via the USB port. A USB flash disk usually has only one volume.

section: s_device_settings

type: paragraph

Note A gray area represents a volume that is disabled. You can click the area to share the specific volume.

section: s_device_settings

type: paragraph

#### Scan

Usually, the router automatically detects any newly attached device. If not, click this button to scan and refresh the screen with the updated information.

section: s_device_settings

type: name

#### Remove

Click this button to safely unmount the USB storage device before physically unplugging it from the USB port.<br><br>Note The Remove button only appears when the USB storage device is connected to the router. When the current volume is busy, you cannot remove the USB storage device.

section: s_device_settings

type: name

#### To set up a file server

1. Attach the USB storage device to the USB port directly or using a USB cable. If the device requires bundled external power, make sure the external power has been connected.

2. The newly attached USB device should be automatically detected by the router and displayed the information under the <b>Device Settings</b> section. If not, click <b>Scan</b>.

section: s_device_settings

type: step

Sharing Settings

section: s_sharing_settings

type: title

#### Network/Media Server Name

This function allows you to access the connected USB storage device with the Network/Media Server Name, namely, visiting \\Network/Media Server Name (for Windows) or smb//Network/Media Server Name (for Mac).

section: s_sharing_settings

type: name

Folder Sharing

section: s_folder_sharing

type: title

This function allows you to customize how to share content on the USB storage device.

section: s_folder_sharing

type: paragraph

#### Share All

Toggle On to share all the files and folders or Off to only share the selected folders.

section: s_folder_sharing

type: name

#### Enable Authentication

Toggle On to enable authentication which requires the users to enter a valid username and password to access all the shared folders.

section: s_folder_sharing

type: name

#### To share a new folder

1. Disable Share All and click Add.

2. Select the folder to share in the Volume Name drop-down list.

3. Click Browse and select the path to the folder to be shared.

4. Specify a name for the folder as you like in the Folder Name field.

Enable Authentication Select the checkbox to enable authentication for this folder sharing, and you will be required to use a username and password to access the folder.

section: s_folder_sharing

type: paragraph

Enable Write Access If you select this checkbox, network clients can modify this folder.

section: s_folder_sharing

type: paragraph

Enable Media Sharing Select this checkbox to enable media sharing for this folder, and you can view photos, play music and watch movies stored in this folder directly from DLNA-supported devices.

section: s_folder_sharing

type: paragraph

Decide the way you share the folder

section: s_folder_sharing

type: paragraph

6. Click Save.

section: s_folder_sharing

type: step

Note <br>1. The router can share eight volumes at most. You can click the bulb icon on the page to detach the corresponding volume you do not need to share. <br>2. For the comprehensive guide, please refer to the User Guide on the product's support page.

section: s_folder_sharing

type: paragraph

## virtualServer · Virtual Servers

Help key: virtualServer

Virtual Servers are used to set up public services on the local network. A virtual server is defined as an external port, and all requests from the Internet to this external port will be redirected to a designated computer, which must be configured with a static or reserved IP address. When you build up a server on the local network and want to share it on the Internet, Virtual Servers can realize the service and provide it to the Internet users.

type: paragraph

The table displays the relevant parameters of the virtual server.

type: paragraph

#### Service Type

Displays the name of your virtual server.

type: name

#### External Port

Displays the port number or a range of ports used by the virtual server.

type: name

#### Internal IP

Displays the IP address of the computer running the service application.

type: name

#### Internal Port

Displays the port number of computer running the service application.

type: name

#### Protocol

Displays the protocol used for the service application TCP, UDP, or All (All protocols supported by the router).

type: name

#### Access Control

##### Only These IP Addresses

If you want to allow access only from specific IP addresses, select <b>Only These IP Addresses</b> and add them to the list. No more than 5 addresses can be added.

display: INCLUDE_IP_RESTRIC_FORWARD_VS

type: name

##### Everyone

If you want to allow access from every IP address, select <b>Everyone</b>.

display: INCLUDE_IP_RESTRIC_FORWARD_VS

type: name

Access Control is used to allow specific IP addresses (no more than 5) or every IP address to access the network. Select an access mode according to your needs.

display: INCLUDE_IP_RESTRIC_FORWARD_VS

type: name

#### To set up a Virtual Server rule

1. Click Add.

2. Select an interface name from the drop-down list.

3. Click View Existing Applications to select a service from the list to automatically populate the appropriate port number in the External Port and Internal Port fields. If the service is not listed, enter the External Port number (e.g. 21) or a range of ports (e.g. 21-25). Leave the Internal Port blank if it is the same as the External Port or enter a specific port number (e.g. 21) if the External Port is a single port.

4. Enter the IP address of the computer running the service application in the Internal IP field.

5. Select a protocol for the service application: TCP, UDP, or All from the Protocol drop-down list.

6. Select Enable This Entry.

7. Click Save.

type: step

<strong>Note</strong><br>1.If you want to disable this entry, click the Bulb icon.<br>2.It is recommended to keep the default settings of Internal Port and Protocol if you are not clear about which port or protocol to use.<br>3.If the local host device is hosting more than one type of available services, you need to create a rule for each service. Please note that the External Port should NOT be overlapped.

type: paragraph

## virtualServerGame · Game Virtual Servers

Help key: virtualServerGame

Game Virtual Servers are used to set up public game services on the local network, making your game experience more stable and faster. A virtual server is defined as an external port, and all requests from the internet to this external port will be redirected to a designated client, which must be configured with a static or reserved IP address. When you build up a game server on the local network and want to share it on the internet, Virtual Servers can realize the service and provide it to the Internet users.

type: paragraph

The table displays the relevant parameters of the game virtual server.

type: paragraph

#### Game Name

Displays the name of your game virtual server entry.

type: name

#### Platform

Displays the platform of your virtual server entry.

type: name

#### External Port

Displays the port number or a range of ports used by the virtual server.

type: name

#### Internal IP

Displays the IP address of the client running the service application.

type: name

#### Protocol

Displays the protocol used for the service application TCP, UDP, or All (All protocols supported by the router).

type: name

#### To Create a Game Virtual Server Rule

1. Click <b>Add</b>.

2. Search for your desired game.

3. If the game is included, select it and click <b>NEXT</b>, and select a WAN in <b>Interface Name</b>. In <b>Platform</b>, select the platform on which you will play the game. Click <b>View Connected Devices</b> to select the client you want to set the virtual server for.

4. If the game is not included, click <b>Add a game manually</b>, and select a WAN in <b>Interface Name</b>. In <b>Game Name</b>, specify a name for this rule. Click <b>View Connected Devices</b> to select the client you want to set the virtual server for.

5. In <b>External Port</b>, specify the port or port range exclusive for gaming (in the format of XX-XX or XX).

6. Select a <b>Protocol</b> (TCP, UDP, or All) according to the real situation.

7. Click <b>Enable This Entry</b>, and click <b>Save</b>.

type: step

<b>Note</b><br>1. If you want to disable this entry, click the Bulb icon.<br>2. If you added a game manually, please view the game’s official website for the port and protocol.<br>3. If the local host device is hosting more than one type of available service, you need to create a rule for each service. Please note that the External Port should NOT be overlapped.

type: paragraph

## voice_advance · Telephone Numbers

Help key: voice_advance

Telephone Numbers allows you to add telephone accounts and to modify their settings.

type: paragraph

#### To add a new telephone number

1. Click Add.

2. Select your Telephony Provider from the drop-down list and then enter the parameters provided by your service provider. If your provider is not listed, select Other. The parameters differ according to your selection.

3. Click Save.

type: step

#### Anonymous Call

With the Anonymous Call function you can block transmission of your caller ID. Then when you call someone, their telephone display will show not your telephone number, but "Unknown" or something similar. 

type: name

#### Anonymous Call Type

Specify which information sends to your telephony provider when suppression of your caller ID (Anonymous Call) is enabled. The default setting CLIR via display name is usually correct. If problems with suppressing the caller ID arise, you can try out a different option.

type: name

Country/Area Code Setting

display: INCLUDE_VOIP_COUNTRY_AREA_CODE

type: title

#### Exception

When you dial a number written in the Exception, these numbers will not be added with country code and area code. The Exception supports filling in *, #, X, x, and digits. X or x represents any single digit.

display: INCLUDE_VOIP_COUNTRY_AREA_CODE

type: name

Advanced Settings

type: title

#### Bound Interface

Select the interface of the SIP server to send and receive VoIP traffic. Select Any_WAN for over-the-Internet connection, or select LAN for over-the-local-network connection.

type: name

#### Locale Selection

Select your location. The router is embedded with the default location-based parameters such as ring tones. The default is Germany.

type: name

#### DSCP for SIP and for RTP

DSCP (Differentiated Services Code Point) is the first 6 bits in the ToS (Tpye of Service) byte. DSCP marking allows you to ensure preferential treatment for higher-priority traffic on the network based on the DSCP value. Select DSCP for the SIP (Session Initiation Protocol) and RTP (Real-time Transport Protocol) respectively. If you are unsure, please keep the default value.

type: name

#### DTMF Relay Setting

##### SIP INFO

Select this option to send DTMF tones in SIP INFO message to the remote end.

type: name

##### RFC2833

Select this option to capture the entered number on the phone's keypad, then convert it into a digital form and send it to the other end; the receiver will generate the tone according to the digital form it receives. This option is recommended as it can still remain the accuracy of DTMF tone when the network traffic congestion occurs.

type: name

##### In-band

Select this option to send the DTMF tone as an audio when you tap the keypad on the phone.

type: name

Select one of the following protocols for DTMF relay setting. If you are unsure of which one to select, please keep the default value.

type: name

#### Registry Expiration Time

Enter the expiration time of the SIP registration.

type: name

#### Registry Retry Interval

Enter the time duration for which the router sends a request to retry registering automatically prior to the Registry Expiration Time. If you are unsure, please keep the default value.

type: name

#### SIP Keep Alive Interval

Enter the SIP keep-alive interval for which the router will sends a UDP packet(0x0b,0x0a) to the SIP server to keep the SIP transport connection alive. Value 0 means disable this feature. If you are unsure, please keep the default value.

display: typeof(INCLUDE_SIP_KEEPALIVE_UI) != 'undefined'

type: name

#### No Answer Time

Enter the duration for your phone to ring when a call comes in. When this duration is exceeded, the incoming call will be hung up.  This feature does not take effect when Voice Mail is turned on or Call Forwarding rule of busy condition is set .

type: name

#### T.38 Support

Select the checkbox to enable T.38 support that allows fax documents to be transferred in real-time between two standard Group 3 facsimile terminals over the Internet or other networks using IP protocols. This function is only effective between two T.38-enabled terminals.

type: name

#### End with #

Select the checkbox to use the pound sign (#) as an end-of-dialing.

type: name

#### Incoming Number Display

Select the display mode for Incoming Number. Expanded Mode will display the date, calling line and call party name, while the simple mode will display the date and calling line

type: name

## voice_basic · Telephone Numbers

Help key: voice_basic

On this page, it allows you to add VoIP accounts and Telephone numbers and to modify their settings.

type: paragraph

#### To add a new telephone account

1. Click Add.

2. Select your Telephony Provider from the drop-down list and then enter the parameters provided by your service provider. If your provider is not listed, select Other. The parameters differ according to your selection.

3. Click Save.

type: step

#### Anonymous Call

With the Anonymous Call function you can block transmission of your caller ID. Then when you call someone, their telephone display will show not your telephone number, but "Unknown" or something similar.

type: name

#### Anonymous Call Type

Specify which information sends to your telephony provider when suppression of your caller ID (Anonymous Call) is enabled. The default setting CLIR via display name is usually correct. If problems with suppressing the caller ID arise, you can try out a different option.

type: name

## voice_callblocks · DND & Call Blocking

Help key: voice_callblocks

DND (Do Not Disturb) allows you to temporarily block all incoming calls based on your specific schedule. The blocked calls will be recorded in the Call Log table. Call Blocking allows you to block unwanted calls and to prevent the router from making certain call types. The blocked calls will not be recorded in the Call Log table.

type: paragraph

DND (Do Not Disturb)

type: title

#### To configure DND

1. Toggle On to enable DND.

2. Specify the days you want to block the incoming calls.

3. Set the start time and end time of the DND period you want to block incoming calls.

type: step

Call Blocking

type: title

#### Incoming Calls

The specified numbers listed under this list are blocked at all time.

type: name

#### To add a new entry

1. Click Add.

2. Select Specific Number and enter the telephone number that you want to block in the Number field, or Anonymous Number to block all unknown calls.

3. Click Save.

type: step

#### Outgoing Calls

The specified call types and numbers listed under this list are not allowed to be called.

type: name

#### To add a new entry

1. Click Add.

2. Select a Call Type from the drop-down list that you want to block. If Call with Specific Number Prefix is selected, add a telephone number prefix in the Number Prefix field.

3. Click Save.

type: step

## voice_callforward · Call Forwarding

Help key: voice_callforward

Call Forwarding allows you to redirect incoming calls to a designated phone number.

type: paragraph

#### To add a new entry

1. Click Add.

2. Select a call type to be forwarded.<br><b>All Incoming Calls: </b>If this option is selected, all incoming calls will be forwarded.<br><b>Calls to the Telephone Number: </b>If this option is selected, select a telephone number from the list. Any incoming calls to this number will be forwarded.<br><b>Calls to the Phone: </b>If this option is selected, select a telephony device from the list. Any incoming calls to this device will be forwarded.<br><b>Calls from a Person in the Telephone Book: </b>If this option is selected, select a contact from the list. Any incoming calls from this contact will be forwarded.<br><b>Calls from the Telephone Number: </b>If this option is selected, enter a specific telephone number. Any incoming calls from this number will be forwarded.

3. Enter a Destination Telephone Number that incoming calls will be redirected to.

4. Select Forward the Calls via from the drop-down list.

5. Select the Call Forward Condition: <br><b>Unconditional: </b>All incoming calls will be redirected to the designated telephone number whether the receiver is busy or not.<br><b>No Answer: </b>Incoming calls that are not answered for the specified time period will be redirected to the designated telephone number.<br><b>Busy:</b> When there is no phone can answer for the incoming call, incoming calls will be redirected to the designated telephone number.

6. If Call Forward Condition is No Answer, you can fill in the <b>Waiting Time</b> to specify how long to wait before redirecting the incoming call.

7. Click Save.

display: !window['INCLUDE_CALLFWD_SCHEDULE']

type: step

#### To add a new entry

1. Click Add.

2. Select a call type to be forwarded.<br><b>All Incoming Calls: </b>If this option is selected, all incoming calls will be forwarded.<br><b>Calls to the Telephone Number: </b>If this option is selected, select a telephone number from the list. Any incoming calls to this number will be forwarded.<br><b>Calls to the Phone: </b>If this option is selected, select a telephony device from the list. Any incoming calls to this device will be forwarded.<br><b>Calls from a Person in the Telephone Book: </b>If this option is selected, select a contact from the list. Any incoming calls from this contact will be forwarded.<br><b>Calls from the Telephone Number: </b>If this option is selected, enter a specific telephone number. Any incoming calls from this number will be forwarded.

3. Enter a Destination Telephone Number that incoming calls will be redirected to.

4. Select Forward the Calls via from the drop-down list.

5. Select the Call Forward Condition: <br><b>Unconditional: </b>All incoming calls will be redirected to the designated telephone number whether the receiver is busy or not.<br><b>No Answer: </b>Incoming calls that are not answered for the specified time period will be redirected to the designated telephone number.<br><b>Busy:</b> When there is no phone can answer for the incoming call, incoming calls will be redirected to the designated telephone number.

6. If Call Forward Condition is No Answer, you can fill in the <b>Waiting Time</b> to specify how long to wait before redirecting the incoming call.

7. Select whether to enable Schedule Function. With Call Forwarding Schedule, you can enable the forwarding rules during a specific period. For example, between 09:00 am and 04:00 pm.

8. Click Save.

display: window['INCLUDE_CALLFWD_SCHEDULE']

type: step

Note If you want to disable this entry, click the Bulb icon.

type: paragraph

## voice_calllog · Call Log

Help key: voice_calllog

Call Log records the details of different types of calls through your router. Toggle On to enable Call Log.

type: paragraph

#### Type

1. When you select a certain type in the dropdown menu, the Call Log will only display the call logs of that type.<br><b>Incoming: </b>The incoming call successfully answered by you or was diverted to voicemail.<br><b>Outgoing: </b>The call made by you.<br><b>Forward: </b>The incoming call that was automatically  redirected to a different destination number.<br><b>Missed: </b>The incoming call that has rung on the your device, but was not answered before it stopped ringing and was not diverted to voicemail.<br><b>Rejected: </b>The incoming call that was blocked by DND(Do Not Disturb) or Call Blocking feature.

type: step

#### Add to Telephone Book

When you click the plus sign on the call log, it will automatically jump to the Telephone Book and add the number to the Private Phone Number so that you can quickly add a telephone book entry.

type: name

## voice_callthrough · Call Through

Help key: voice_callthrough

Call Through allows you to place calls using the router even when you are not at home, which may help you lower your long-distance or international calling costs.

type: paragraph

#### To configure Call Through

1. Toggle On to enable Call Through.

2. Select the number to be used to receive the call in Number for Incoming list.

3. Select the number to be used to forward the call to the destination number in the Number for Outgoing list. You can also select Auto to let the router make the decision.

4. Set a new PIN. It is a four-digit code to be entered every time you want to forward the call to the destination number. The default is 0000.

5. You are recommended to enable Keep Only Accept Calls from the Numbers Below, and click Add More Numbers to add the numbers that are allowed to call through. Otherwise, all calls will be accepted.

6. Click Save.

type: step

#### Now you can follow the process below to call through

1. When you are not at home, call the Number for Incoming you selected in step 2.

2. Input the PIN when you hear the tone. Remember to end the PIN with a #.

3. Dial the number you actually want to call.

type: step

## voice_dectadv · DECT Settings

Help key: voice_dectadv

Toggle On to enable DECT and configure your DECT handsets.

type: paragraph

Registration

type: title

Use the default PIN or enter a new PIN to register your DECT handset. The default is 0000.

type: paragraph

Radio Field Strength

type: title

##### Reduce DECT Field Strength

Select the checkbox to enable this function which will decrease the base transmit power and shorten the DECT handset signal coverage.

type: name

##### Eco DECT

Select this option if all registered handsets support Eco mode. In this mode, all DECT bases and DECT handsets do not emit any signal when they are in standby for more than one minute.

type: name

Change the radio field strength by configuring these 2 functions.

type: paragraph

Security

type: title

This option is enabled by default to make DECT/CAT-iq security effective. If disabled, CAT-iq handset will be unable to receive or place a phone call.

type: paragraph

## voice_digitmap · Digit Map

Help key: voice_digitmap

A digit map can be used to match digits to control numbers from being dialed. A number can only be dialed out when the sequence of its digits matches the digit map.

type: paragraph

#### To use the digit map

1. Enter a digit map rule by referring to the example settings.

2. Save the settings. Now, only the numbers matching the digit map can be dialed out.

type: step

## voice_electionRule · Call Rules

Help key: voice_electionRule

Call Rules allows you to call different types of numbers using different outgoing numbers if you have more than one telephone account.

type: paragraph

#### To add a new rule

1. Click Add.

2. Select type of Outgoing Call Match from the drop-down list, including Mobilephone, International Call, Prefix Match and Exact Match. Mobilephone type will match all numbers that start with 015, 016 and 017.  International Call type will match all numbers that start with 00. Prefix Match type allows you to enter the prefix of numbers to be matched in Call Number Prefix. Exact Match type allows you to enter the whole number to be matched in Call Number.

3. If you slect Prefix Match, when your dialing number starts with Call Number Prefix, this rule will take effect. If you select Exact Match, only when your dialing number is same as Call Number, this rule will take effect. If the Call Number Prefix and the Call Number are the same when you have Prefix Match rule and Exact Match rule at the same time, the Exact Match rule will take precedence.

4. Select a Number for Outgoing Calls from the drop-down list. If the dialing number matches the defined call type, number prefix or whole number, the outgoing call will be made using the number you specified.

5. Click Save.

type: step

## voice_telebook · Telephone Book

Help key: voice_telebook

There are two functions on this page, Telephone Book and Emergency Number. Telephone Book allows you to save contact details and assign a speed dial number to the contact.  Emergency Number helps to make a call for help when emergency occurs.

type: paragraph

Telephone Book

type: title

This table displays details of all contacts.

type: paragraph

#### To add a new contact

1. Click Add.

2. Enter the Last Name and First Name of your contact.

3. Enter the Private Phone Number, Work Phone Number, and Mobile Phone Number.

4. Select the Speed Dial Number Type and enter the Speed Dial Number (between 01 and 99) or enter **7 before entering the Speed Dial Number if you want to assign one to this contact. This function allows you to quickly place a call with fewer numbers to dial. Simply press the speed dial number you entered followed by # to place a call.

5. Click Save.

type: step

Emergency Number Settings

type: title

#### Emergency Number

Toggle On to enable Emergency Number which allows your telephony device to call a specific contact when the handset is picked up but no operation is done within a specific time period.

type: name

#### No Operation Time

Select a time period from the drop-down list to specify the time period before the phone makes the call automatically.

type: name

#### Emergency Number 1/2/3/4/5

Enter up to 5 telephone numbers for emergency calls. The phone will call these numbers in order if the previous call is not answered.

type: name

## voice_telephony · Telephony Devices

Help key: voice_telephony

Telephony Devices allows you to configure phone settings for all registered devices.

type: paragraph

#### Number for Incoming Calls

Displays the assigned number of your telephony device to receive incoming calls through your router.

type: name

#### Internal Number

Displays the number used to make calls between telephony devices that are connected to the router. This number is fixed and cannot be changed.

type: name

#### Number for Outgoing Calls

Displays the number used by your telephony devices to make outgoing calls through your router. The default is Auto, which means the router will select an available number to be the outgoing number.

type: name

#### Fax Mode

Select the checkbox to enable fax mode.When fax mode is enabled, the codec used for outgoing calls on the device supports only G.711. For incoming calls, all the codecs supported by the device will used for negotiation. When fax mode is disable, both incoming and outgoing calls will use all the codecs supported by the device.

display: ('INCLUDE_CODEC_ACCORDING_ENDPT') in window && ('INCLUDE_FAX_MODE') in window && INCLUDE_CODEC_ACCORDING_ENDPT === 1 && INCLUDE_FAX_MODE === 1

type: name

#### To modify a telephony device

1. Click the Edit Icon that corresponds to the device you wish to modify.

2. Edit the Device Name.

3. Select the Number for Outgoing Calls from the drop-down list.

4. Select the Number for Incoming Calls.

5. Select the VAD Support checkbox to enable this function. VAD (Voice Activity Detection) saves bandwidth consumption by avoiding transmission of silence packets. It also ensures that the bandwidth is reserved only when voice activity is activated. It is enabled by default.

6. Adjust the Speaker Gain slider to control the speaker sound.

7. Adjust the Mic Gain slider to control the sound of the microphone.

8. Click Save.

display: INCLUDE_DECT

type: step

#### To modify a telephony device

1. Click the Edit Icon that corresponds to the device you wish to modify.

2. Select the Number for Outgoing Calls from the drop-down list.

3. Select the Number for Incoming Calls.

4. Select the VAD Support checkbox to enable this function. VAD (Voice Activity Detection) saves bandwidth consumption by avoiding transmission of silence packets. It also ensures that the bandwidth is reserved only when voice activity is activated. It is enabled by default.

5. Adjust the Speaker Gain slider to control the speaker sound.

6. Adjust the Mic Gain slider to control the sound of the microphone.

7. Click Save.

display: !INCLUDE_DECT

type: step

#### > Register New DECT Handset

Click to register a new DECT handset by following the on-screen instructions. For more details,please refer to the Application Guide on TP-Link official website <a target="_blank" href="http://www.tp-link.com">http://www.tp-link.com</a>.

display: INCLUDE_DECT

type: name

## voice_usbmail · Voice Mail

Help key: voice_usbmail

Voice Mail allows callers to leave voice messages on the router's flash memory or a USB storage device with the appropriate configuration files when calls are not answered.

display: 'INCLUDE_FLASH_VOICEMAIL' in window && INCLUDE_FLASH_VOICEMAIL === 1

type: paragraph

Voice Mail allows callers to leave voice messages on an external USB storage device with the appropriate configuration files when calls are not answered. To use this function, plug the USB storage device into the USB port on the router.

display: !('INCLUDE_FLASH_VOICEMAIL' in window) || !INCLUDE_FLASH_VOICEMAIL

type: paragraph

Voice Mail Settings

type: title

#### To configure Voice Mail

1. Toggle On to enable Voice Mail.

2. Enter the duration in the Waiting Time field for the incoming calls to go to voicemail when there is no response. This feature does not take effect when Call Forwarding rule of busy condition is set.

3. Select the Greeting for Voice mail to use either the default or your custom greeting for the voice mail. You can click the Play icon to play the greeting.<br><strong>Note</strong>: Pick up the phone (analog phone or DECT handset) and dial *30 to record a personalized greeting for your voice mail.

4. Enter a value in seconds in the Voice Mail Duration field to limit the length of each voice mail.

5. (Optional) If you want to listen to your voice mails remotely, toggle On to enable Remote Access to Voice Mail and create a PIN in the Remote Access PIN field.<br><strong>Note</strong>: To access your voice mail remotely, dial the number for incoming calls. When your personal greeting starts, press *. Enter your Remote Access PIN when prompted.

6. (Optional) If you want to get notified by e-mail when a new voice mail is received, enable Push Notification via E-mail for Voice Mails.

7. Click Save.

type: step

Voice Mail List

type: title

This table displays details of all recorded voice mails.

type: paragraph

## voice_usbmailBasic · Voice Mail

Help key: voice_usbmailBasic

Voice Mail allows callers to leave voice messages when calls are not answered. You can listen to your voicemails whenever you want.

display: 'INCLUDE_FLASH_VOICEMAIL' in window && INCLUDE_FLASH_VOICEMAIL === 1

type: paragraph

Voice Mail allows callers to leave voice messages on an external USB hard drive or a USB flash disk with the appropriate configuration files when calls are not answered. To use this function, plug the USB hard drive or a USB flash disk into the USB port on the router.

display: !('INCLUDE_FLASH_VOICEMAIL' in window) || !INCLUDE_FLASH_VOICEMAIL

type: paragraph

Voice Mail Settings

type: title

#### Voice Mail

Toggle On to enable Voice Mail. By default, this function is disabled.

type: name

Voice Mail List

type: title

This table displays details of all received voice mails.

type: paragraph

## voice_voiceapp · tpPhone

Help key: voice_voiceapp

tpPhone allows registered mobile devices (phones or tablets) to make VoIP calls via the router's network.

type: paragraph

To register your mobile device, you need to configure the router and the tpPhone app.

type: paragraph

#### To configure the router

1. Toggle On to enable tpPhone.

2. Use the default PIN (0000) or enter a new PIN in the PIN field. It should be entered on the tpPhone app during registration.

3. Click Save.

type: step

Registration

type: title

Your tpPhone must be registered on the product for you to make calls. For registration, a PIN is required. Define the PIN here (create a new one or keep the default 0000) and enter it on the tpPhone during registration.

type: paragraph

## voice_volte_on_modem · VoLTE

Help key: voice_volte_on_modem

VoLTE (Voice over LTE) allows you to make phone calls over a 4G LTE network. Toggle on VoLTE to enable this feature. If VoLTE is disabled or unsupported, the router uses CSFB (Circuit Switched FallBack) to fall back to the 3G network for telephony service.Note To use this feature, your carrier must also support VoLTE calls. If you are not sure about it, contact your carrier for help.

type: paragraph

## vpnClient · VPN Client

Help key: vpnClient

The VPN Client feature allows you to connect selected clients on the local area network (LAN) to a remote VPN server via a VPN (Virtual Private Network). To use the VPN Client feature, you need to confirm the VPN connection type (such as OpenVPN, PPTP, etc.) with your VPN service provider, then create a VPN connection and select the LAN clients that will have access to the remote VPN server.

section: s_vpnClient

type: paragraph

#### Description

Specify a name to distinguish different VPN servers.

section: s_vpnClient

type: name

#### VPN Type

Select the service type for the VPN server.

section: s_vpnClient

type: name

#### OpenVPN

##### Username(Optional)

Enter the username provided by the OpenVPN server.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

##### Password(Optional)

Enter the password provided by the OpenVPN server.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

##### Import .ovpn File

Click Browse to import the .ovpn file provided by the OpenVPN server, and wait for the progress bar to complete.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

##### Import the CA file or edit the .ovpn file manually

###### Import CA File

Import CA Certificate File.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

###### Manual Settings

Configure the .ovpn file manually.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

If necessary, you can import the CA file or edit the .ovpn file manually.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

Select the OpenVPN protocol to connect to the VPN server.

display: INCLUDE_VPN_CLIENT_OPENVPN == 1

section: s_openvpnClient

type: name

#### PPTP

##### VPN Server

The VPN server address can be provided as either a domain name or an IP address (for example: 218.18.1.73).

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

##### Username

The PPTP authentication username provided by the VPN server provider.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

##### Password

The PPTP authentication password provided by the VPN server provider, paired with the username.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

##### Encryption

###### Auto

Automatically selects the optimal encryption.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

###### Max(MPPE)

Maximum level for encryption.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

###### None

No encryption. It is not recommended due to security risks.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

Select the encryption type supported by the VPN server.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

Select the PPTP protocol to connect to the VPN server.

display: INCLUDE_VPN_CLIENT_PPTP == 1

section: s_pptpvpnClient

type: name

#### WireGuard

##### Import WireGuard File

Import the WireGuard config file, and you can edit the .conf file manually.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Interface

The information of the local network interface.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Private Key

The private key validates the uniqueness of the interface.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Address

The tunnel IP/subnet.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Peer

The information of the peer network interface.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Public Key

The public key used by the local interface and the peer.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Allowed IPs

The source IPs within the data packets can be transmitted.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Endpoint Address

The WireGuard VPN server IP.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Endpoint Port

The WireGuard VPN server port.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### Persistent Keepalive

The time interval to ensure the VPN connection.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

##### DNS Server

Enter the DNS server.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

Select the WireGuard VPN protocol to connect to the VPN server.

display: INCLUDE_VPN_CLIENT_WIREGUARD == 1

section: s_openvpnClient

type: name

#### Enable This Entry

Enable this entry to connect to the VPN server.

section: s_vpnClient

type: name

#### Device List

Add clients that need to communicate over the VPN tunnel to allow those specified clients to access the VPN server.

section: s_vpnClient

type: name

## vpnStatus · VPN Connections

Help key: vpnStatus

This page displays the current status of VPN clients connected to the various VPN servers hosted on this router.
OpenVPN, PPTP  VPN & IPSec VPN: Shows the list of clients for each service.
WireGuard: Displays the pre-configured peer accounts for the WireGuard server.

section: s_vpn_connections

type: paragraph

## wan · Internet Connections

Help key: wan

This table displays details of all the Internet connections you have set up. You can modify settings in an existing connection or add a new connection on this page.

type: paragraph

#### To add an Internet connection

Click Add and configure the corresponding parameters.

type: name

#### DSL Modulation Type

Select the modulation type of your DSL connection.

display: INCLUDE_VDSLWAN

type: name

#### VPI

Enter the VPI assigned by your ISP to specify the virtual path between endpoints in an ATM network.

display: INCLUDE_ADSLWAN

type: name

#### VCI

Enter the VCI assigned by your ISP to specify the virtual channel endpoints in an ATM network.

display: INCLUDE_ADSLWAN

type: name

#### VLAN ID

Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.

type: name

<br><br>Select the Internet Connection Type and enter the corresponding parameters.

type: paragraph

Internet Connection Type Static IP

type: title

Select this type if you are provided with a specific (fixed) IP address, subnet mask, gateway, and DNS parameters by your ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Gateway/Primary DNS/Secondary DNS/Default Gateway

Enter the information provided by your ISP and select a WAN Interface from the Default Gateway drop-down list as the IPv4 default gateway.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Gateway/Primary IPv6 DNS/Secondary IPv6 DNS/IPv6 Default Gateway

Enter the information provided by your ISP and select a WAN Interface from the Default Gateway drop-down list as the IPv6 default gateway.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type Dynamic IP

type: title

Select this type if you are provided with a DHCP server connection by the ISP.

type: paragraph

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### IP Address/Subnet Mask/Gateway/Default Gateway

These parameters are automatically assigned by the DHCP server from your ISP.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### IPv6 Address/Prefix Length/IPv6 Gateway

These parameters are automatically assigned by the DHCPv6 server from the ISP.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Default Gateway

Select a WAN Interface from the drop-down list as the IPv6 default gateway.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### MTU Size

The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Get IP Using Unicast DHCP

Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.

type: name

##### Use the Following DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

##### Host Name

Enter a value into this field to specify the host name of the router.

type: name

type: name

Internet Connection Type PPPoE

type: title

Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.

type: paragraph

#### Enable Internet Domain

Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername

type: name

#### Username/Password/Confirm Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

type: name

#### Connection Mode

##### Auto

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

type: name

##### On Demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

type: name

##### Manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

type: name

#### Authentication Type

##### Auto

If Auto (default), the router automatically determines the authentication type used by the ISP.

type: name

##### PAP

If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.

type: name

##### CHAP

If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.

type: name

##### MS-CHAP

If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.

type: name

Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.

type: name

#### IPv4

Select the checkbox to enable IPv4.

type: name

#### Default Gateway

Select a WAN Interface from the drop-down list as the IPv4 default gateway.

type: name

#### IPv6

IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.

type: name

#### Addressing Type

Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces. Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.

type: name

#### IPv6 Default Gateway

Select a WAN Interface from the drop-down list as the IPv6 default gateway.

type: name

#### IPv6 Tunnel

##### DS-Lite

Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.

type: name

##### 6rd

###### IPv4 Mask Length

The IPv4 mask length of the selected WAN connection.

type: name

###### 6rd Prefix

The prefix of the 6rd tunnel.

type: name

###### 6rd Prefix Length

The length of the 6rd prefix.

type: name

###### Border Relay IPv4 Address

The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.

type: name

Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.

type: name

##### 6to4

Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.

type: name

##### MAP-T/MAP-E

###### BRIPv6Prefix (Len)

Specify the IPv6 prefix (length) of the MAP Border Relay (BR).

type: name

###### PSID (Offset/Length)

Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).

type: name

###### BMR

Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.

type: name

###### FMR

Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.

type: name

Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).

type: name

IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.

type: name

Click <b>Advanced</b> to view more advanced settings.

type: paragraph

#### Advanced

##### Service Name/Access Concentrator Name

By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.

type: name

##### MTU Size

<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.

type: paragraph

The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.

type: name

##### Full-cone NAT

It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

type: name

##### Use the IP specified by ISP

If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.

type: name

##### Echo Request Interval

Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.

type: name

##### Use the Following DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use IPv6 Specified by ISP

Select this checkbox and enter the IP address and gateway provided by your ISP.

type: name

##### Use the Following IPv6 DNS Address

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

type: name

##### Use Public DNS Server when DNS disrupted

When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.

display: INCLUDE_ENABLE_PUBLIC_DNS

type: name

type: name

Internet Connection Type PPPoA

display: INCLUDE_ADSLWAN

type: title

Select this type if your Internet Service is enabled by telephone line (xDSL) and provided with a username and password by the ISP .

display: INCLUDE_ADSLWAN

type: paragraph

#### Username/Password/Confirm Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

display: INCLUDE_ADSLWAN

type: name

#### Connection Mode

##### Auto

In this mode, the Internet connection reconnects automatically any time it gets disconnected.

display: INCLUDE_ADSLWAN

type: name

##### On Demand

In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.

display: INCLUDE_ADSLWAN

type: name

##### Manually

In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).

display: INCLUDE_ADSLWAN

type: name

Select an appropriate connection mode that determines how to connect to the Internet.

display: INCLUDE_ADSLWAN

type: name

#### Authentication Type

##### Auto

If Auto (default), the router automatically determines the authentication type used by the ISP.

display: INCLUDE_ADSLWAN

type: name

##### PAP

If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.

display: INCLUDE_ADSLWAN

type: name

##### CHAP

If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.

display: INCLUDE_ADSLWAN

type: name

##### MS-CHAP

If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.

display: INCLUDE_ADSLWAN

type: name

Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.

display: INCLUDE_ADSLWAN

type: name

#### Default Gateway

Select a WAN Interface from the drop-down list as the IPv4 default gateway.

display: INCLUDE_ADSLWAN

type: name

Click <b>Advanced</b> to view more advanced settings.

display: INCLUDE_ADSLWAN

type: paragraph

#### Advanced

##### MTU Size

<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.

display: INCLUDE_ADSLWAN

type: paragraph

The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.

display: INCLUDE_ADSLWAN

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

display: INCLUDE_ADSLWAN

type: name

##### Use the IP specified by ISP

If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.

display: INCLUDE_ADSLWAN

type: name

##### Echo Request Interval

Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.

display: INCLUDE_ADSLWAN

type: name

##### Use the Following DNS Addresses

If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.

display: INCLUDE_ADSLWAN

type: name

display: INCLUDE_ADSLWAN

type: name

Internet Connection Type IPoA

display: INCLUDE_ADSLWAN

type: title

Select this type if your ISP provides an IPoA connection.

display: INCLUDE_ADSLWAN

type: paragraph

#### IP Address/Subnet Mask

Enter the IP address and subnet mask provided by the ISP.

display: INCLUDE_ADSLWAN

type: name

#### Gateway/Primary DNS/Secondary DNS Server

Enter your preferred gateway and DNS server.

display: INCLUDE_ADSLWAN

type: name

#### Default Gateway

Select a WAN Interface from the drop-down list as the IPv4 default gateway.

display: INCLUDE_ADSLWAN

type: name

Click <b>Advanced</b> to view more advanced settings.

display: INCLUDE_ADSLWAN

type: paragraph

#### Advanced

##### MTU Size

The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.

display: INCLUDE_ADSLWAN

type: name

##### NAT

This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.

display: INCLUDE_ADSLWAN

type: name

##### IGMP Proxy

IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.

display: INCLUDE_ADSLWAN

type: name

display: INCLUDE_ADSLWAN

type: name

Internet Connection Type Bridge

type: title

Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.

type: paragraph

MAC Clone

type: title

Select the appropriate MAC Clone method as you need.

type: paragraph

#### Do NOT Clone MAC Address

Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.

type: name

#### Clone Current Computer MAC Address

Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.

type: name

#### Use Custom MAC Address

Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.

type: name

Interface Binding

type: title

Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.

type: paragraph

## wanBasicDSL · Internet Connection Setup

Help key: wanBasicDSL

You can set up a new Internet connection on this page.

type: paragraph

#### Mobile Data

It is enabled by default. You can disable it to prohibit Internet access.

display: INCLUDE_LTEWAN

type: name

#### Network Mode

The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.

display: INCLUDE_LTEWAN

type: name

#### Profile Name

The name of the profile you've selected.

display: INCLUDE_LTEWAN

type: name

#### PDP Type

Select the type of your PDP (Packet Data Protocol).

display: INCLUDE_LTEWAN

type: name

#### APN

Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.

display: INCLUDE_LTEWAN

type: name

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.

display: INCLUDE_LTEWAN

type: name

#### Authentication Type

Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.

display: INCLUDE_LTEWAN

type: name

<br><br>Select the Internet Connection Type and enter the corresponding parameters.

type: paragraph

#### VLAN ID

Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.

type: name

DSL

type: title

#### ISP List

Select your ISP (Internet Service Provider) from the drop-down list.

type: name

#### DSL Modulation Type

Select the modulation type used for your DSL connection.

type: name

#### VPI

Enter the VPI assigned by your ISP to specify the virtual path between endpoints in an ATM network.

type: name

#### VCI

Enter the VCI assigned by your ISP to specify the virtual channel endpoints in an ATM network.

type: name

#### VLAN ID

Select the checkbox to enable the VLAN ID feature.

type: name

#### VLAN ID (1 - 4094)

Enter the VLAN ID provided by your ISP.

type: name

#### Internet Status

Display the Internet Status when you click Save.

type: name

#### Internet Connection Type

Select the connection type and enter corresponding parameters provided by your ISP.

type: name

#### Username/Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

type: name

SFP

type: title

Small Form-factor Pluggable. If your router has an SFP slot, you can insert a fiber-optic or copper SFP transceiver to provide the router with additional high-speed WAN or LAN interfaces. For specific use cases and transceiver type to be used, please contact us or your ISP.

display: window['INCLUDE_WISP_DE']

type: paragraph

#### VLAN ID

Select the checkbox to enable the VLAN ID feature.

type: name

#### VLAN ID (1 - 4094)

Enter the VLAN ID provided by your ISP.

type: name

#### Internet Connection Type

Select the connection type and enter corresponding parameters provided by your ISP.

type: name

EWAN

type: title

#### VLAN ID

Select the checkbox to enable the VLAN ID feature.

type: name

#### VLAN ID (1 - 4094)

Enter the VLAN ID provided by your ISP.

type: name

#### Internet Status

Display the Internet Status when you click Save.

type: name

#### Internet Connection Type

Select the connection type and enter corresponding parameters provided by your ISP.

type: name

#### Username/Password

Enter the username and password provided by the ISP. These fields are case-sensitive.

type: name

## wanBasicEWAN_MODE · Internet Connection Setup

Help key: wanBasicEWAN_MODE

You can set up a new Internet connection on this page.

type: paragraph

#### Mobile Data

It is enabled by default. You can disable it to prohibit Internet access.

display: INCLUDE_LTEWAN

type: name

#### Network Mode

The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.

display: INCLUDE_LTEWAN

type: name

#### Profile Name

The name of the profile you've selected.

display: INCLUDE_LTEWAN

type: name

#### PDP Type

Select the type of your PDP (Packet Data Protocol).

display: INCLUDE_LTEWAN

type: name

#### APN

Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.

display: INCLUDE_LTEWAN

type: name

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.

display: INCLUDE_LTEWAN

type: name

#### Authentication Type

Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.

display: INCLUDE_LTEWAN

type: name

<br><br>Select the Internet Connection Type and enter the corresponding parameters.

type: paragraph

#### VLAN ID

Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.

type: name

PPPoE

type: title

#### Enable Internet Domain

Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername

type: name

#### PPPoE Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive.

type: name

Dynamic IP

type: title

Select if the IP address and Subnet Mask are assigned automatically by the ISP.

type: paragraph

Static IP

type: title

Select if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by the ISP, and enter these information into the corresponding fields.

type: paragraph

Internet Connection Type L2TP/PPTP

type: title

#### Username/Password

Enter the username and password provided by your ISP. These fields are case-sensitive.

type: name

#### Secondary Connection (Dynamic IP or Static IP)

##### Dynamic IP

Select this if the IP address and Subnet Mask are assigned automatically by your ISP.

type: name

##### Static IP

Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.

type: name

type: name

#### VPN Server IP/Domain Name

Enter the VPN Server IP Address or Domain Name provided by your ISP.

type: name

## wireguardvpn · Wireguard VPN

Help key: wireguardvpn

With Wireguard VPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.

type: paragraph

#### Account List

##### To add a Wireguard VPN client configuration

1. Click Add.

###### Username

Enter a name for the Wireguard VPN client.

display: INCLUDE_WISP_DE

type: name

###### Tunnel IP

Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server. Follow the configuration of the Wiguard server tunnel IP. Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.

display: INCLUDE_WISP_DE

type: name

###### Allowed IPs/Netmask

Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0 or ::/, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.According to the Account tunnel IP configuration, if the tunnel IP is for a single-stack IPv4, it is single-stack IPv4; if the tunnel IP is for dual-stack IPv4 and IPv6, it is dual-stack IPv4 and IPv6.

display: INCLUDE_WISP_DE

type: name

###### PresharedKey

Select to give a presharedkey of the Wireguard VPN client. It can be used to verify client connection requests with Server Key. It can increase the security of the connection.

display: INCLUDE_WISP_DE

type: name

Configure the parameters according to the following explanation.

display: INCLUDE_WISP_DE

type: paragraph

3. Click Save

display: INCLUDE_WISP_DE

type: step

Then you can click the Download icon to export the configuration file and install on the Wireguard VPN client utility, or click the Share icon to share QR-Code and use mobile Wireguard VPN app to scan it.

display: INCLUDE_WISP_DE

type: paragraph

The table displays information of all Wireguard VPN clients on the router.

display: INCLUDE_WISP_DE

type: name

#### Tunnel IP Address/Netmask

Enter the Wireguard VPN sever tunnel IP address and netmask.Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.

type: name

#### Listen Port

Enter a communication port number between 1024 and 65535. The default and common service port is 1197.

type: name

#### Persistent Keepalive

Enter the time interval for sending keepalive messages which Wireguard VPN server use to detect the existence of a connection. The default value is 25 seconds.

type: name

#### Client Access

##### Home Network Only

Client can only access the home network. The client's default route will not be changed.

type: name

##### Internet and Home Network

Client can access the home network, and Internet sites or services with a geographic limitation when you are out of the country. The client's default route will be altered.

type: name

Select the access type for the Wireguard VPN client.

type: name

#### Allow DNS

Select to give the client a DNS to handle DNS requests from the client ,and then you can access the internet through the VPN

type: name

Server Key

type: title

This is the key used by Wireguard VPN server to verify client connection requests. It will be automatically generated when enable Wireguard VPN server for the first time. Please do not renew it unless necessary. If renewed, then the configuration files corresponding to all Wireguard VPN clients also need to be updated, otherwise the connection cannot be established.

type: paragraph

Account List

display: !INCLUDE_WISP_DE

type: title

The table displays information of all Wireguard VPN clients on the router.

display: !INCLUDE_WISP_DE

type: paragraph

#### To add a Wireguard VPN client configuration

1. Click Add.

###### Username

Enter a name for the Wireguard VPN client.

display: !INCLUDE_WISP_DE

type: name

###### Tunnel IP

Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server. Follow the configuration of the Wiguard server tunnel IP. Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.

display: !INCLUDE_WISP_DE

type: name

###### Allowed IPs/Netmask

Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0 or ::/, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.According to the Account tunnel IP configuration, if the tunnel IP is for a single-stack IPv4, it is single-stack IPv4; if the tunnel IP is for dual-stack IPv4 and IPv6, it is dual-stack IPv4 and IPv6.

display: !INCLUDE_WISP_DE

type: name

Configure the parameters according to the following explanation.

display: !INCLUDE_WISP_DE

type: paragraph

3. Click Save

display: !INCLUDE_WISP_DE

type: step

Then you can click the Download icon to export the configuration file and install on the Wireguard VPN client utility, or click the Share icon to share QR-Code and use mobile Wireguard VPN app to scan it.

display: !INCLUDE_WISP_DE

type: paragraph

VPN Client Installation Guide

type: title

##### To connect the client devices to the Wireguard VPN server

1. Select Enable VPN Server.

2. Configure the Wireguard VPN server parameters (Tunnel IP Address/Netmask, Listen Port, Persistent Keepalive and Client Access) and click Save.

3. Add a Wireguard VPN client account and click Download icon to export the configuration file.

4. On the client devices, download and install the Wireguard VPN client utility from the website www.wireguard.com.The official supported platforms include Windows, Mac OSX, and Linux.

5. Launch the Wireguard VPN client utility and add a new VPN connection using the saved configuration file to connect the client device to the VPN server.

type: step

Before you configure the Wireguard VPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for WAN port. And make sure the external port of NAT settings is not the service port, and the System Time is synchronized with Internet.

type: paragraph

Note To learn more about Wireguard VPN clients, visit the website www.wireguard.com.

type: paragraph

## wirelessAdv · Advanced Settings

Help key: wirelessAdv

#### 2.4GHz | 5GHz Advanced Settings

This section allows you to configure the parameters of traffic transmission rules in WiFi networks. It's recommended to keep the default settings if you are not sure of the proper ones.

display: INCLUDE_WIFI_6G != 1

type: name

#### 2.4GHz | 5GHz | 6GHz Advanced Settings

This section allows you to configure the parameters of traffic transmission rules in WiFi networks. It's recommended to keep the default settings if you are not sure of the proper ones.

display: INCLUDE_WIFI_6G == 1

type: name

#### Beacon Interval

Enter a value between 40 and 1000 in milliseconds to determine the duration between beacon packets that are broadcasted by the router to synchronize the WiFi network. The default is 100 milliseconds.

type: name

#### RTS Threshold

Enter a value between 1 and 2346 to determine the packet size of data transmission through the router. By default, the RTS (Request to Send) Threshold size is 2346. If the packet size is greater than the preset threshold, the router sends Request to Send frames to a particular receiving station and negotiates the sending of a data frame, or else the packet will be sent immediately.

type: name

#### DTIM Interval

This value determines the internal of DTIM (Delivery Traffic Indication Message). Enter a value between 1 and 255 internals. The default interval is 1, indicating the DTIM interval is the same as Beacon Interval.

type: name

#### Group Key Update Period

Enter the number of seconds (minimum 30) to control the time interval for the encryption key automatic renewal. The default is 0, indicating no key renewal.

type: name

#### WMM (WiFi Multimedia)

This feature guarantees the packets with high-priority messages being transmitted preferentially. WMM is enabled compulsively under 802.11n or 802.11ac mode. It is strongly recommended to enable WMM.

type: name

#### Short GI

This function is enabled by default and recommended to increase the packet capacity by the GI (Guard Interval) time.

type: name

#### AP Isolation

If you want to confine and restrict all WiFi devices connected to the network from interacting with each other, but still able to access the Internet, select the checkbox to enable AP Isolation.

type: name

#### Airtime Fairness

Select this checkbox to enable the Airtime Fairness(ATF) feature that allows you to optimize the throughput of each flow. The ATF traffic scheduler uses the per-destination airtime targets to balance airtime usage across flow destinations.

display: INCLUDE_WIFI_ATF

type: name

#### Fast Roaming (802.11r)

This feature allows a client device to roam quickly in environments implementing the WPA2 Enterprise security, by ensuring that the client device does not need to re-authenticate to the RADIUS server every time it roams from one access point to another. It’s recommended that you keep the feature enabled for better roaming experiences.

display: INCLUDE_WIFI_11R

type: name

#### Zero-Wait DFS

Zero-Wait DFS (Dynamic Frequency Selection) allows the router to immediately reselect a new channel once radar signal is detected on a channel allocated to radar devices to ensure lag-free network experience.

display: INCLUDE_WIFI_ZERO_WAIT_DFS

type: name

WDS

display: 0

type: title

#### 2.4GHz/5GHz WDS

WDS (Wireless Distribution System) Bridging feature allows you to extend the WiFi network coverage by bridging with an AP (access point) in a wireless LAN (local area network).

display: 0

type: name

#### To enable WDS

1. Select to enable the WDS Bridging.

2. To bridge a network by Scan feature: click Scan to scan and display all available networks and select the network you want to bridge with. The SSID (network name), MAC Address, and Security will be automatically populated.<br/>Or to bridge a network manually: enter the SSID (network name) and MAC Address of the network to be bridged. Select a Security type and enter related parameters, which should be the same as the network to be bridged.

3. Click <b>Save</b>.

display: 0

type: step

## wirelessBasic · Wi-Fi Settings

Help key: wirelessBasic

You can configure the Wi-Fi settings (SSID, password, etc.) on this page.

type: paragraph

#### Band Steering

Select this checkbox to enable Band Steering. This function helps devices run faster by assigning them to best wireless bands based on actual conditions to balance network demands.

display: INCLUDE_WIFI_BANDSTEERING && INCLUDE_ONEMESH

type: name

#### Band Steering

Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.

display: INCLUDE_WIFI_BANDSTEERING && INCLUDE_EASYMESH

type: name

#### 2.4GHz/5GHz Wi-Fi

Select this checkbox to enable the 2.4GHz/5GHz/6GHz WiFi radio frequency.

display: INCLUDE_WIFI_6G != 1

type: name

#### 2.4GHz/5GHz/6GHz Wireless Network

Select this checkbox to enable the 2.4GHz/5GHz/6GHz wireless radio frequency.

display: INCLUDE_WIFI_6G == 1

type: name

#### MLO Network

Select this checkbox to enable the MLO network.

display: INCLUDE_WIFI_MLO == 1

type: name

#### Wi-Fi Name (SSID)

We recommend that you modify the Wi-Fi name (SSID) to your own one. Please note that this field is case-sensitive, so the letter casing matters.

type: name

#### Hide SSID

Select if you want to hide the 2.4GHz/5GHz network name (SSID) from the wireless network list. Once selected, the SSID will not be broadcast and you need to manually join the network.

type: name

#### Password

Change your Wi-Fi password to one of your choice. Your new password can be between 8 and 63 characters in length and can include ASCII characters (both uppercase and lowercase) as well as hexadecimal characters.

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

type: name

#### Password

##### Enter a password that meets the following requirements:

1. The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

2. The password should not have consecutive identical characters and should not be the same as Network Name (SSID).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: step

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

## wirelessExtended · Extended Network Settings

Help key: wirelessExtended

#### Extended funtion

Enable or disable the  wireless function of the Ranger Extender.

type: name

#### 2.4GHz | 5GHz

Select 2.4GHz or 5GHz to change the corresponding settings.

type: name

#### Network Name (SSID)

You are recommended to change the network name (SSID). This field is case-sensitive.

type: name

#### Hide SSID

Select if you want to hide the network name (SSID) from the wireless network list. When selected, the SSID will not be broadcast and you need to manually join the network.

type: name

#### Security

##### No Security

Select this option to disable the wireless security. This is not recommended.

type: name

##### WPA/WPA2 Personal

###### Version

Select a security version. WPA2-PSK is more secure. If you are not sure, select Auto.

type: name

###### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

type: name

###### Password

Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.

type: name

Select this option to enable the wireless security. This is highly recommended to protect the wireless network from unauthorized access. If selected, configure the following.

type: name

##### WEP

###### Type

Select an authentication type for the wireless network. If you are not sure, select Auto.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

###### Key Selected

Select which of the four keys will be used and create a WEP key in the Key Value field. Wireless clients need to enter the matching WEP key to connect to your network.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

###### WEP Key Format

Either use ASCII format or select Hexadecimal. ASCII format is a combination of alphabetic and numeric characters. Hexadecimal format is a combination of the number (0-9) and letters (A-F, a-f).

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

###### Key Type

###### 64-bit

Allows you to enter 10 hexadecimal digits (0-9, A-F, a-f) or 5 ASCII characters into the WEP Value field.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

###### 128-bit

Allows you to enter 26 hexadecimal digits (0-9, A-F, a-f) or 13 ASCII characters into the WEP Value field.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

Select a WEP key length.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

###### Key Value

Create a WEP key.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

Select this option to enable basic authentication method if any of the client devices can only access the wireless using WEP (Wired Equivalent Privacy).

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

type: name

Select one of the following security options

type: name

#### Transmit Power

Select either High, Middle, or Low to specify the data transmit power. The default and recommended setting is High.

type: name

## wirelessHost · Connect to Host Network

Help key: wirelessHost

#### Netwwork Roaming

If network roaming is enabled, STA will roam between the Range Extender and RooAP automatically according to the  wireless environment.

display: 0

type: name

#### Connect to 2.4GHz/5GHz Network

Enable or disable to connect the extender to an existing 2.4GHz/5GHz network.

type: name

#### Host  SSID

Enter the case-sensitive SSID of the host network which the extender will be connecting to, or click <b>Wireless Scanner</b> and select a Wi-Fi network.

type: name

#### Scan

Click this button to scan and display all available Wi-Fi networks within range that you want the extender to connect to. Once a network is selected, the SSID of that network will automatically populate.

type: name

#### Security

Select one of the security options to match with the host network.

type: name

#### No Security

This option disables the wireless security.

type: name

#### WPA-PSK

This option supports only TKIP (Temporal Key Integrity Protocol) which provides a good level of security.

type: name

#### WPA2-PSK

This option supports AES (Advanced  encryption ) encryption that provides a better level of security than WPA-PSK. It is recommended.

type: name

#### WEP

This option is the most basic form of wireless security that can be used if your client devices can only access wireless using WEP (Wired Equivalent Privacy).

type: name

## wirelessLanStat · LAN Clients Traffic statistics

Help key: wirelessLanStat

This table displays Traffic statistics of all online clients.

type: paragraph

## wirelessSchedule · WiFi Schedule

Help key: wirelessSchedule

With WiFi Schedule, you can turn off WiFi during a specific period. For example, between 00:00 am and 07:00 am.

type: paragraph

<strong>Note</strong><br> This function will enable the WiFi radio first.

type: paragraph

## wirelessSettings · WiFi Settings

Help key: wirelessSettings

#### 2.4GHz | 5GHz

Select 2.4GHz or 5GHz to change the corresponding settings.

display: INCLUDE_WIFI_6G != 1

section: s_wireless_settings

type: name

#### 2.4GHz | 5GHz | 6GHz

Select 2.4GHz, 5GHz or 6GHz to change the corresponding settings.

display: INCLUDE_WIFI_6G == 1

section: s_wireless_settings

type: name

#### MLO

With MLO, WiFi 7 supports establishing multiple links between the Station (STA, such as your phone) and WiFi access point (AP, such as your router). For clients supporting MLO, enable MLO can increase throughput, reduce latency, and improve reliability.

display: INCLUDE_WIFI_MLO == 1

section: s_mlo_settings

type: name

#### BandSteering

Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.

display: INCLUDE_WIFI_BANDSTEERING == 1 && !INCLUDE_WISP_DE

section: s_band_steering

type: name

#### OFDMA (Orthogonal Frequency-Division Multiple Access)

OFDMA enables multiple users to transmit data simultaneously, and thus greatly improves speed and efficiency. Noted that only when your clients also support OFDMA, can you fully enjoy the benefits.

display: INCLUDE_WIFI_OFDMA == 1

section: s_wireless_settings

type: name

#### TWT (Target Wake Time)

Target Wake Time allows 802.11ax routers and clients to negotiate their periods to transmit and receive data packets. Clients only wake up at TWT sessions and remain in sleep mode for the rest of the time, which significantly extend their battery life.

display: INCLUDE_WIFI_TWT == 1

section: s_wireless_settings

type: name

#### BSS Coloring

BSS Coloring is a way to address the increased spatial reuse rate due to overlapping basic service sets (OBSS) and to reduce the competitive overhead of the MAC tier due to overlapping BSS.

display: INCLUDE_WIFI_BSSCOLOR == 1

section: s_wireless_settings

type: name

#### WiFi Radio

Tick this checkbox to turn on the WiFi network.

section: s_wireless_settings

type: name

#### Wi-Fi Name (SSID)

You are recommended to change the network name (SSID). This field is case-sensitive.

section: s_wireless_settings

type: name

#### Hide SSID

Select if you want to hide the network name (SSID) from the wireless network list. When selected, the SSID will not be broadcast and you need to manually join the network.

section: s_wireless_settings

type: name

#### Encryption

##### No Encryption

Select this option to disable the WiFi Encryption. It will put your home network at high risk and is not recommended.

section: s_wireless_settings

type: name

##### WPA/WPA2/WPA3 Personal

###### Version

Select a security version. WPA3-SAE is more secure, but make sure your wireless clients support this. If you are not sure, select Auto.'

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### Password

Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.

display: !INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

section: s_wireless_settings

type: name

###### Password

###### 1

The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

display: !INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

###### 2

The password should not have consecutive identical characters and should not be the same as Network Name (SSID).

display: !INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

Enter a password that meets the following requirements:

display: !INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

Select this option to enable the wireless encryption. It is highly recommended to protect the wireless network from unauthorized access. If selected, configure the following for the security options:

section: s_wireless_settings

type: name

##### Version

Select a security version. WPA3-SAE is more secure. However, please make sure your WiFi device support WPA3-SAE before enabling it. If you are not sure, please select Auto.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### Password

Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.

display: INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

section: s_wireless_settings

type: name

##### Password

###### 1

The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

display: INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

###### 2

The password should not have consecutive identical characters and should not be the same as Network Name (SSID).

display: INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

Enter a password that meets the following requirements:

display: INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

section: s_wireless_settings

type: name

##### WPA/WPA2 Enterprise

###### Version

Select a security version. WPA2 is more secure. If you are not sure, select Auto.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### RADIUS Server IP

Enter the IP address of the RADIUS server.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### RADIUS Server Port

Enter the port number of the RADIUS server.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

###### RADIUS Server Password

Enter the shared password of the RADIUS server.

display: !INCLUDE_WISP_DE

section: s_wireless_settings

type: name

Select this option to enable the more advanced authentication method using a RADIUS (Remote Authentication Dial In User Service) server. If selected, WPS function will be disabled.

section: s_wireless_settings

type: name

##### Version

Select a security version. WPA2 is more secure. If you are not sure, select Auto.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### Encryption

Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### RADIUS Server IP

Enter the IP address of the RADIUS server.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### RADIUS Server Port

Enter the port number of the RADIUS server.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### RADIUS Server Password

Enter the shared password of the RADIUS server.

display: INCLUDE_WISP_DE

section: s_wireless_settings

type: name

##### WEP

###### Type

Select an authentication type for the wireless network. If you are not sure, select Auto.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

###### Key Selected

Select which of the four keys will be used and create a WEP key in the Key Value field. Wireless clients need to enter the matching WEP key to connect to your network.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

###### WEP Key Format

Either use ASCII format or select Hexadecimal. ASCII format is a combination of alphabetic and numeric characters. Hexadecimal format is a combination of the number (0-9) and letters (A-F, a-f).

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

###### Key Type

###### 64-bit

Allows you to enter 10 hexadecimal digits (0-9, A-F, a-f) or 5 ASCII characters into the WEP Value field.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

###### 128-bit

Allows you to enter 26 hexadecimal digits (0-9, A-F, a-f) or 13 ASCII characters into the WEP Value field.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

Select a WEP key length.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

###### Key Value

Create a WEP key.

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

Select this option to enable basic authentication method if any of the client devices can only access the wireless using WEP (Wired Equivalent Privacy).

display: INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0

section: s_wireless_settings

type: name

Select one of the following security options

section: s_wireless_settings

type: name

#### Mode

Select a transmission mode.

section: s_wireless_settings

type: name

#### PSC

When PSC (Preferred Scanning Channel) is enabled, only channels with higher connectivity will be reserved to ensure 6GHz device connections.

display: INCLUDE_WIFI_6G == 1

section: s_wireless_settings

type: name

#### Channel

Select an operating channel for the WiFi network. It is recommended to leave the channel to Auto if you are not experiencing the intermittent WiFi connection issue.

section: s_wireless_settings

type: name

#### Channel Width

Select a channel width (bandwidth) for the wireless network. If you are not sure, select Auto.

section: s_wireless_settings

type: name

#### Transmit Power

Select either High, Middle, or Low to specify the data transmit power. The default and recommended setting is High.

section: s_wireless_settings

type: name

#### WiFi Button

Tick this checkbox to enable the WiFi hardware button.

display: INCLUDE_TP_GPIO_BTN_FUNC_CTRL && (INCLUDE_TP_GPIO_BTN_WIFI || INCLUDE_TP_GPIO_BTN_WIFI_WPS)

section: s_wireless_settings

type: name

#### Channel Optimization

Perform wireless channel optimization to improve the quality of your wireless signal. You can choose automatic optimization (set execution policies for periodic automatic execution) or immediate optimization (perform only once)

section: s_wireless_settings

type: name

#### Band Steering

Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.

display: INCLUDE_WIFI_BANDSTEERING == 1 && INCLUDE_WISP_DE

section: s_band_steering

type: name

## wirelessStat · Online WiFi Clients

Help key: wirelessStat

This table displays details of all connected wireless clients.

type: paragraph

## wlGuestDulBandAdv · Guest Network

Help key: wlGuestDulBandAdv

Guest Network allows you to set up a separate wireless network with a separate network name (SSID) and password that your guests can use to access the Internet.

type: paragraph

Settings

type: title

This function allows you to provide Wi-Fi access for guests without disclosing the main network.

type: paragraph

#### Allow Guests to Access Each Other

Select this checkbox to allow the WiFi devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.

type: name

#### Allow Guests to Access My Local Network

Select this checkbox to allow the WiFi devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as Neighbor Discovery Protocol, Samba, Ping, and FTP.

display: INCLUDE_EASYMESH_TS == 0

type: name

#### Allow Guests to Access My USB Storage Sharing

Select this checkbox to allow WiFi devices on the Guest Network to access the contents on your shared USB storage.

display: 0

type: name

#### QoS Settings

Select this checkbox to configure QoS (Quality of Service) priority for the Guest Network.

display: 0

type: name

2.4GHz/5GHz WiFi

display: INCLUDE_WIFI_6G != 1

type: title

2.4GHz/5GHz/6GHz WiFi

display: INCLUDE_WIFI_6G == 1

type: title

#### Enable Guest WiFi

Select this checkbox to enable the Guest Network feature.

type: name

#### Network Name (SSID)

Either use the default Guest SSID or create a new name (up to 32 characters).

type: name

#### Hide SSID

Select this checkbox if you want to hide the Guest SSID from the Wi-Fi network list.

type: name

#### WiFi Security

##### WiFi Security off

Select this option to disable the WiFi encryption. It will lead to network security risks and is not recommended.

type: name

##### WPA/WPA2-Personal

Select this option to enable WiFi encryption. This is highly recommended to protect the Guest Network from unauthorized access. Please select also the encryption method as following:

type: name

##### Version

Select a security version. WPA2-PSK is more secure. If you are not sure, select Auto.

type: name

##### Encryption

Select a security encryption type. AES is suggested. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n (WiFi 5) mode. Besides, using TKIP will disable the WPS function. If you are not sure, please select Auto.

type: name

##### Password

Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

type: name

##### Password

###### 1

The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

###### 2

The password should not have consecutive identical characters and should not be the same as WiFi name (SSID).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Enter a password that meets the following requirements:

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Select one of the following security options

type: name

## wlGuestDulBandBasic · Guest Network

Help key: wlGuestDulBandBasic

This function allows you to provide Wi-Fi access for guests without disclosing the main network.

type: paragraph

#### Allow Guests to Access Each Other

Select this checkbox to allow the WiFi end-devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.

type: name

#### Allow Guests to Access My Local Network

Select this checkbox to allow the WiFi devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as network neighbors, Samba, Ping, and FTP.

display: INCLUDE_EASYMESH_TS == 0

type: name

#### Allow Guests to Access My USB Storage Sharing

Select this checkbox to allow wireless devices on the Guest Network to access the shared contents on your USB storage device.

display: INCLUDE_USB_STORAGE == 1

type: name

#### Enable Guest Network

Select this checkbox to enable the Guest Network feature.

type: name

#### WiFi Name (SSID)

Either use the default Guest SSID or create a new name (up to 32 characters).

type: name

#### Hide SSID

Select this checkbox if you want to hide the Guest SSID from the Wi-Fi network list.

type: name

#### Security

##### No Security

By default, the Guest Network security is set to No Security; anyone can access.

type: name

##### Set Password

Create a password for the Guest Network between 8 and 63 ASCII characters or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1

type: name

##### Set Password

###### 1

The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

###### 2

The password should not have consecutive identical characters and should not be the same as WiFi Name (SSID).

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Enter a password that meets the following requirements:

display: INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1

type: name

Select a security option for the Guest Network

type: name

## wps · WPS

Help key: wps

WPS (Wi-Fi Protected Setup) provides you with an easier approach to set up a security-protected Wi-Fi connection.

section: s_wps_settings

type: paragraph

#### Push Button (recommended)

This method allows you to easily connect any WPS-enabled device to the wireless network. Click the Start WPS button on the screen. Within two minutes, press the WPS button on the client device.

section: s_wps_settings

type: name

#### Router's PIN

The default PIN can be found on the label of the router. Click Generate to get a new PIN or click Default to restore the current PIN to its factory default PIN.

display: !window['INCLUDE_ITTIM']

section: s_router_pin

type: name

#### Client's PIN

This method allows you to add a wireless device manually. Enter the device's PIN in the field and then click Connect.

section: s_wps_settings

type: name

## wtfast · Game Server Acceleration

Help key: wtfast

Game Server Acceleration automatically optimizes route selection, connecting your gaming device with WTFast Application to the game server via the shortest route for the lowest latency and ping time.

type: paragraph
